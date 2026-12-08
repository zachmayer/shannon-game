"""sg, the benchmark's commands. Each one runs on this machine."""

import asyncio
from pathlib import Path

import click
from pydantic_ai.exceptions import UserError

from shannon_game import closed, panel, picks, questions, report, words
from shannon_game.answers import cache
from shannon_game.answers.run import Run


@click.group()
def main() -> None:
    """Shannon Game Bench: how well closed LLMs guess the next word of text published after training."""


@main.command("words")
@click.option(
    "--scores",
    type=click.Path(path_type=Path, file_okay=False),
    default=panel.SCORES,
    show_default=True,
    help="everything-is-tokens' score cache: its outputs/scores/ folder.",
)
def words_command(scores: Path) -> None:
    """Share each open model's cached loss out over every document's words, into outputs/words/. Documents
    already there are skipped."""
    open_models = panel.open_models()
    models = panel.panel()
    others = sorted({model.name for model in open_models} - {model.name for model in models})
    click.echo(
        f"{len(models)} of {len(open_models)} open models; no tokenizer.json: {', '.join(others) or 'none'}"
    )
    for document in panel.documents().values():
        if words.cached(document, models) is None:
            losses = words.word_losses(scores, document, models)
            words.save(document, models, losses)
            click.echo(f"{document.doc_id}  {len(losses.words):,} words")


@main.command("picks")
def picks_command() -> None:
    """Pick every document's twenty hardest words, the ones the open models lose the most on, into
    outputs/results/picked_words.csv, from outputs/words/."""
    picks.write(panel.documents().values(), panel.panel())
    count = sum(map(len, picks.read().values()))
    click.echo(f"{count:,} picked words in {picks.PICKED}")


@main.command("questions")
def questions_command() -> None:
    """Build a question for every picked word from the best open model's samples there (make samples), into
    outputs/results/candidates.csv."""
    model = panel.best_open_model()
    try:
        all_questions, skipped = questions.build(panel.documents().values(), model)
    except ValueError as error:  # a picked word the model hasn't sampled at
        raise click.ClickException(str(error)) from error
    questions.write(all_questions)
    sizes = sorted(len(question.candidates) for question in all_questions)
    reasons = "".join(f"; {count:,} with none: {reason}" for reason, count in skipped.most_common())
    click.echo(
        f"{len(all_questions):,} questions of {len(all_questions) + skipped.total():,} picked words in "
        f"{questions.CANDIDATES}, their candidates written by {model.name}{reasons}\n"
        f"candidates per question: fewest {sizes[0]}, median {sizes[len(sizes) // 2]}, most {sizes[-1]}"
    )


@main.command("answers")
@click.option(
    "--model",
    "names",
    multiple=True,
    required=True,
    help="A closed model in inputs/models.toml (repeatable).",
)
@click.option(
    "--cap",
    type=click.FloatRange(min=0, min_open=True),
    required=True,
    help="Dollars at list prices: no question is asked once the run has spent this.",
)
@click.option("--concurrency", default=4, show_default=True, help="Documents asked about at once, per model.")
@click.option("--again", is_flag=True, help="Also ask the questions a model gave no ranking for.")
@click.option(
    "--no-document",
    "control",
    is_flag=True,
    help="Ask the control instead: every fifth question of a document, without its text.",
)
def answers_command(
    names: tuple[str, ...], cap: float, concurrency: int, *, again: bool, control: bool
) -> None:
    """Ask each MODEL every question it hasn't answered, through its API, into outputs/answers/. It needs
    the lab's key in the environment: ANTHROPIC_API_KEY, OPENAI_API_KEY or GOOGLE_API_KEY."""
    documents = panel.documents()
    try:
        models = closed.choose(closed.read(), names, documents.values())
    except ValueError as error:  # a model that can't be asked
        raise click.ClickException(str(error)) from error
    run = Run(models, documents, questions.read(), cap, concurrency, again=again)
    if control:
        run = run.control()
    click.echo(run.plan())
    try:
        stopped = asyncio.run(run.ask())
    except UserError as error:  # a lab's key that isn't set
        raise click.ClickException(str(error)) from error
    for model in run.models:
        click.echo(cache.summary(model, run.documents, run.questions))
    click.echo(f"spent ${run.spent:,.4f} of the ${cap:,g} cap, at list prices")
    if stopped:
        raise click.ClickException("Stopped; run it again to ask the rest:\n" + "\n".join(stopped))


@main.command("report")
def report_command() -> None:
    """Report every closed model that has answered every question: outputs/results/ranks.csv and
    models.csv, and the README's ranking and chart."""
    models, documents, all_questions = closed.read(), panel.documents(), questions.read()
    table = report.report(models, documents, all_questions)
    for model in models:
        if 0 < len(cache.cached(model, documents, all_questions)) < len(all_questions):
            click.echo(f"not reported: {cache.summary(model, documents, all_questions)}")
    if table is None:
        click.echo(report.NOT_YET)
    else:
        click.echo(table.to_string(float_format=lambda value: f"{value:.3f}"))
