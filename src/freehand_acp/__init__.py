"""ACP entrypoint: run Freehand's ACP server with the model this bench uses.

Harbor's `acp` agent wants a `python-uv` project whose entrypoint speaks ACP
over stdio. Freehand already does (`freehand acp`); this only fixes the
model/provider so the bench compares models and not configurations.
"""

from __future__ import annotations

import os
import sys


def main() -> int:
    from freehand.acp import run

    model = os.environ.get("FREEHAND_BENCH_MODEL", "mistral-large-4")
    provider = os.environ.get("FREEHAND_BENCH_PROVIDER", "openai-chat")
    api_base = os.environ.get("FREEHAND_BENCH_API_BASE", "http://host.docker.internal:8789/v1")
    api_key_env = os.environ.get("FREEHAND_BENCH_API_KEY_ENV", "SHIM_KEY")
    effort = os.environ.get("FREEHAND_BENCH_EFFORT", "high")

    # The key is read from the environment by the provider, and the task
    # container does not carry it: set it here, where this process is the
    # container's agent.
    os.environ.setdefault(api_key_env, os.environ.get("FREEHAND_BENCH_API_KEY", "none"))

    overrides = {
        "model": model,
        "provider": provider,
        "api_base": api_base,
        "api_key_env": api_key_env,
    }
    if effort:
        overrides["reasoning_effort"] = effort

    return run(overrides)


if __name__ == "__main__":
    sys.exit(main())
