"""sg, the benchmark's commands. Each one runs on this machine."""

import asyncio
from dataclasses import replace

import click
import httpx2
import modal
from pydantic_ai.exceptions import UserError

from shannon_game import closed, month, page, questions, report
from shannon_game.answers import cache
from shannon_game.answers.run import Run
from shannon_game.paid import APP


@click.group()
def main() -> None:
    """Shannon Game Benchmark: how well closed LLMs rank what comes next in text published after training."""


@main.command("questions")
def questions_command() -> None:
    """Build every document's questions from the open model's samples (make samples), into
    outputs/results/candidates.csv."""
    model = month.GEMMA
    try:
        all_questions = questions.build(month.documents().values(), model)
    except ValueError as error:  # too few samples
        raise click.ClickException(str(error)) from error
    questions.write(all_questions)
    click.echo(f"{len(all_questions):,} questions in {questions.CANDIDATES}, with phrases by {model.name}")


@main.command("page")
def page_command() -> None:
    """Build docs/index.html, the page that walks through every question, from the questions (make questions)
    and the open model's samples (make samples)."""
    try:
        page.write(month.documents(), questions.read(), month.GEMMA)
    except ValueError as error:  # no samples
        raise click.ClickException(str(error)) from error
    click.echo(f"every question is in {page.PAGE}")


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
    "--no-passage",
    "control",
    is_flag=True,
    help="Ask the control instead: every fifth question of a document, without its passage.",
)
def answers_command(
    names: tuple[str, ...], cap: float, concurrency: int, *, again: bool, control: bool
) -> None:
    """Ask each MODEL every question it hasn't answered and no model has refused, through its API, into
    outputs/answers/. It needs its key in the environment: ANTHROPIC_API_KEY, OPENAI_API_KEY,
    GOOGLE_API_KEY or OPENROUTER_API_KEY."""
    documents, every_model, all_questions = month.documents(), closed.read(), questions.read()
    try:
        models = closed.choose(every_model, names, documents.values())
    except ValueError as error:  # a model that can't be asked
        raise click.ClickException(str(error)) from error
    run = Run(models, documents, all_questions, cap, concurrency, again=again)
    if control:
        run = run.control()
    run = replace(run, questions=cache.unrefused(every_model, documents, run.questions))
    if stale := [file for model in run.models for file in cache.stale(model, documents.values())]:
        msg = (
            f"{len(stale)} files hold answers asked another way, or about another text, which new answers "
            f"would replace. Move them aside first: one is {stale[0]}"
        )
        raise click.ClickException(msg)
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
    models, documents, all_questions = closed.read(), month.documents(), questions.read()
    table = report.report(models, documents, all_questions)
    scored = cache.unrefused(models, documents, all_questions)
    for model in models:
        if 0 < len(cache.cached(model, documents, scored)) < len(scored):
            click.echo(f"not reported: {cache.summary(model, documents, scored)}")
    if table is None:
        click.echo(report.NOT_YET)
    else:
        click.echo(table.to_string(float_format=lambda value: f"{value:.3f}"))


@main.command("paid-idle")
def paid_idle_command() -> None:
    """Fail if the paid service is running a job, which a deploy would cut off. MODAL_PROFILE picks its
    workspace. It asks the service over HTTP: reading its Dict here would unpickle what a hijacked container
    could have written there."""
    try:
        url = modal.Server.from_name(APP, "Site").get_url()
    except modal.exception.NotFoundError:  # no deploy yet
        url = None
    if url is None:
        click.echo("The service isn't deployed.")
        return
    if httpx2.get(f"{url}/status", timeout=30).raise_for_status().text != "idle":
        msg = "A job is running. Deploy once it's done: its page shows its progress."
        raise click.ClickException(msg)
    click.echo("No job is running.")
