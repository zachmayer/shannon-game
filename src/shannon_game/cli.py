"""sg, the benchmark's commands. Each one runs on this machine."""

import asyncio
from pathlib import Path

import click
from everything_is_tokens import inputs

from shannon_game import answers, closed, hard, panel, questions, report


@click.group()
def main() -> None:
    """Shannon Game Benchmark: how well closed LLMs guess the next word of text published after training."""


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


@main.command("hard")
def hard_command() -> None:
    """List every document's ten hardest words in outputs/results/hard_words.csv, from outputs/words/."""
    hard.write(inputs.read_documents(panel.DOCUMENTS), panel.panel())
    click.echo(f"{len(hard.read()):,} hard words in {hard.HARD_WORDS}")


@main.command("questions")
def questions_command() -> None:
    """Build a question for every hard word that every open model has guessed at (make guesses), into
    outputs/results/candidates.csv."""
    built = questions.build(
        inputs.read_documents(panel.DOCUMENTS), inputs.parse_models(panel.MODELS.read_text())
    )
    questions.write(built)
    sizes = sorted(len(question.candidates) for question in built)
    click.echo(
        f"{len(built):,} questions of {len(hard.read()):,} hard words in {questions.CANDIDATES}; "
        f"candidates per question: median {sizes[len(sizes) // 2]}, most {sizes[-1]}"
    )


@main.command("answers")
@click.option(
    "--model",
    "names",
    multiple=True,
    required=True,
    help="A closed model in inputs/models.toml (repeatable).",
)
@click.option("--concurrency", default=4, show_default=True, help="Documents asked about at once, per model.")
def answers_command(names: tuple[str, ...], concurrency: int) -> None:
    """Ask each MODEL every question it hasn't answered, through its API, into outputs/answers/. It needs
    the lab's key in the environment: ANTHROPIC_API_KEY, OPENAI_API_KEY or GOOGLE_API_KEY."""
    documents = {document.doc_id: document for document in inputs.read_documents(panel.DOCUMENTS)}
    try:
        chosen = closed.choose(closed.parse(closed.MODELS.read_text()), names, list(documents.values()))
    except ValueError as error:
        raise click.ClickException(str(error)) from error
    asked = questions.read()
    for model in chosen:
        todo = list(answers.unanswered(model, documents, asked))
        click.echo(
            f"{model.name}: {len(todo):,} questions to ask, roughly ${answers.rough_usd(model, todo):,.2f}"
        )

    async def everyone() -> list[list[str]]:
        return await asyncio.gather(
            *(answers.ask_all(model, documents, asked, concurrency) for model in chosen)
        )

    if failed := [line for lines in asyncio.run(everyone()) for line in lines]:
        raise click.ClickException("Documents failed; run it again to ask them again:\n" + "\n".join(failed))


@main.command("report")
def report_command() -> None:
    """Score every closed model that has answered every question, into outputs/results/models.csv."""
    documents = {document.doc_id: document for document in inputs.read_documents(panel.DOCUMENTS)}
    asked = questions.read()
    found = [report.result(model, documents, asked) for model in closed.parse(closed.MODELS.read_text())]
    results = [one for one in found if one is not None]
    if not results:
        msg = f"No model has answered all {len(asked):,} questions: sg answers"
        raise click.ClickException(msg)
    report.write(results)
    click.echo(report.table(results))
