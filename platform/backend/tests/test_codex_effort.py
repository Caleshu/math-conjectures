import json
from pathlib import Path
from types import SimpleNamespace

import pytest

from app.llm.codex import CodexProvider


@pytest.mark.parametrize("effort", ("xhigh", "max", "ultra"))
def test_passes_requested_effort_without_api_credentials(monkeypatch, effort):
    monkeypatch.setenv("OPENAI_API_KEY", "test-placeholder")
    monkeypatch.setenv("CODEX_API_KEY", "test-placeholder")

    def run(cmd, **kwargs):
        assert cmd[cmd.index("-c") + 1] == f'model_reasoning_effort="{effort}"'
        assert "OPENAI_API_KEY" not in kwargs["env"]
        assert "CODEX_API_KEY" not in kwargs["env"]
        Path(cmd[cmd.index("-o") + 1]).write_text('{"ok": true}')
        return SimpleNamespace(returncode=0, stderr="", stdout=json.dumps({
            "type": "turn.completed", "usage": {"input_tokens": 1, "output_tokens": 1}
        }))

    monkeypatch.setattr("app.llm.codex.subprocess.run", run)
    out = CodexProvider("codex", "gpt-6.2-astra", 30).complete_json(
        system="test", prompt="test", schema={"type": "object"}, effort=effort
    )
    assert out.data == {"ok": True}
