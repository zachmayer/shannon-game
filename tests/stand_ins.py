"""What the tests use in place of the real thing."""

from everything_is_tokens import inputs

# An open model, as the submodule's inputs/models.toml lists one.
OPEN_MODEL = inputs.Model(
    name="tiny",
    hf="org/tiny",
    revision="0" * 40,
    gpu="L4",
    start_token="<s>",
    trust_remote_code=False,
    base=True,
    gated=False,
    size_gb=1.0,
    precision="bfloat16",
    moe=False,
)
