"""sg, the benchmark's commands. Each one runs on this machine."""

from pathlib import Path

import click
from everything_is_tokens import inputs

from shannon_game import panel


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
