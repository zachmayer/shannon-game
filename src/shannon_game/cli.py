"""sg, the benchmark's commands. Each one runs on this machine."""

import asyncio
from pathlib import Path

import click
from everything_is_tokens import inputs
from pydantic_ai.exceptions import ModelAPIError, UserError

from shannon_game import answers, closed, panel, picks, questions, report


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
@click.option("--limit", type=int, help="Only the first LIMIT documents.")
def words_command(scores: Path, limit: int | None) -> None:
    """Share each open model's cached loss out over every document's words, into outputs/words/. Documents
    already there are skipped."""
    everyone = inputs.parse_models(panel.MODELS.read_text())
    models = panel.panel()
    without = sorted({model.name for model in everyone} - {model.name for model in models})
    click.echo(
        f"{len(models)} of {len(everyone)} open models; no tokenizer.json: {', '.join(without) or 'none'}"
    )
    for document in inputs.read_documents(panel.DOCUMENTS)[:limit]:
        if panel.load(document, models) is None:
            losses = panel.word_losses(scores, document, models)
            panel.save(document, models, losses)
            click.echo(f"{document.doc_id}  {len(losses.words):,} words")


@main.command("picks")
def picks_command() -> None:
    """Pick the ten words of every document that tell the open models apart, into
    outputs/results/picked_words.csv, from outputs/words/."""
    picks.write(inputs.read_documents(panel.DOCUMENTS), panel.panel(), panel.open_scores())
    click.echo(f"{len(picks.read()):,} picked words in {picks.PICKED}")


@main.command("questions")
def questions_command() -> None:
    """Build a question for every picked word from the best open model's samples there (make samples), into
    outputs/results/candidates.csv."""
    model = panel.best(inputs.parse_models(panel.MODELS.read_text()), panel.open_scores())
    try:
        built, skipped = questions.build(inputs.read_documents(panel.DOCUMENTS), model)
    except ValueError as error:  # a picked word the model hasn't sampled at
        raise click.ClickException(str(error)) from error
    questions.write(built)
    sizes = sorted(len(question.candidates) for question in built)
    without = "".join(f"; {count:,} with none: {reason}" for reason, count in skipped.most_common())
    click.echo(
        f"{len(built):,} questions of {len(built) + skipped.total():,} picked words in "
        f"{questions.CANDIDATES}, their candidates written by {model.name}{without}\n"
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
    documents = {document.doc_id: document for document in inputs.read_documents(panel.DOCUMENTS)}
    asked = questions.read()
    try:
        chosen = closed.choose(closed.parse(closed.MODELS.read_text()), names, list(documents.values()))
        if control:
            chosen = [answers.control(model) for model in chosen]
            asked = answers.control_questions(asked)
        told = answers.NO_DOCUMENT if control else answers.INSTRUCTIONS
        askers = [answers.asker(model.api, told) for model in chosen]
    except (ValueError, UserError) as error:  # a model that can't be asked, or a lab's key that isn't set
        raise click.ClickException(str(error)) from error
    for model in chosen:
        todo = list(answers.unanswered(model, documents, asked, again=again))
        rough = answers.rough_usd(model, todo, shown=not control)
        click.echo(f"{model.name}: {len(todo):,} questions to ask, roughly ${rough:,.2f}")
    budget = answers.Budget(cap)

    async def everyone() -> list[ModelAPIError | None]:
        runs = (
            answers.ask_all(
                made,
                model,
                documents,
                asked,
                budget=budget,
                concurrency=concurrency,
                again=again,
                shown=not control,
            )
            for made, model in zip(askers, chosen, strict=True)
        )
        return await asyncio.gather(*runs)

    stopped = asyncio.run(everyone())
    for model in chosen:
        click.echo(answers.summary(model, documents, asked))
    click.echo(f"spent ${budget.spent:,.4f} of the ${cap:,.2f} cap, at list prices")
    failed = [
        f"{model.name}: {type(failure).__name__}: {failure}"
        for model, failure in zip(chosen, stopped, strict=True)
        if failure is not None
    ]
    left = sum(len(list(answers.unanswered(model, documents, asked, again=again))) for model in chosen)
    if budget.is_spent and left:
        failed.append(f"the cap of ${cap:,.2f} is spent, with {left:,} questions left to ask")
    if failed:
        raise click.ClickException("Stopped; run it again to ask the rest:\n" + "\n".join(failed))


@main.command("report")
def report_command() -> None:
    """Report every closed model that has answered every question: outputs/results/ranks.csv and
    models.csv, and the README's ranking and chart."""
    documents = {document.doc_id: document for document in inputs.read_documents(panel.DOCUMENTS)}
    asked = questions.read()
    models = closed.parse(closed.MODELS.read_text())
    table = report.report(models, documents, asked)
    for model in models:
        answered = len(report.ranks(model, documents, asked))
        if 0 < answered < len(asked):
            click.echo(f"not reported: {answers.summary(model, documents, asked)}")
    if table is None:
        click.echo(report.NOT_YET)
    else:
        click.echo(table.to_string(float_format=lambda value: f"{value:.3f}"))
