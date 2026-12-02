"""The launcher finds the plugin data directory from a plain shell.

Claude Code sets CLAUDE_PLUGIN_ROOT and CLAUDE_PLUGIN_DATA for skills, agents
and hooks, but not for a terminal or the Bash tool. Before this fix the
launcher then looked for the runtime in a fallback directory that
`/seo-pl setup` never wrote, and reported "runtime is not ready".
"""

from __future__ import annotations

import importlib.util
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("seo_pl_runtime_cache", ROOT / "scripts/runtime.py")
assert SPEC and SPEC.loader
runtime = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(runtime)


def _cache_install(tmp_path: Path, marketplace: str = "digicyfr-polish-seo") -> Path:
    root = tmp_path / ".claude" / "plugins" / "cache" / marketplace / "seo-pl" / "1.0.1"
    (root / "scripts").mkdir(parents=True)
    (root / ".claude-plugin").mkdir()
    (root / ".claude-plugin" / "plugin.json").write_text('{"name":"seo-pl","version":"1.0.1"}\n', encoding="utf-8")
    (root / "requirements.txt").write_text("requests>=2\n", encoding="utf-8")
    return root


@pytest.fixture
def no_plugin_env(monkeypatch: pytest.MonkeyPatch) -> None:
    for name in ("CLAUDE_PLUGIN_ROOT", "CLAUDE_PLUGIN_DATA", "SEO_PL_DATA_DIR"):
        monkeypatch.delenv(name, raising=False)


def test_data_dir_is_inferred_from_the_cache_path(tmp_path: Path, no_plugin_env: None) -> None:
    root = _cache_install(tmp_path)
    data_dir, mode = runtime._data_dir(root)
    assert mode == "plugin-inferred"
    assert data_dir == (tmp_path / ".claude" / "plugins" / "data" / "seo-pl-digicyfr-polish-seo").resolve()


def test_cache_install_with_git_metadata_is_still_a_plugin(tmp_path: Path, no_plugin_env: None) -> None:
    # Marketplace installs from a git repository can keep .git in the cache copy.
    root = _cache_install(tmp_path)
    (root / ".git").mkdir()
    assert runtime._data_dir(root)[1] == "plugin-inferred"


def test_explicit_plugin_data_still_wins(tmp_path: Path, monkeypatch: pytest.MonkeyPatch,
                                         no_plugin_env: None) -> None:
    root = _cache_install(tmp_path)
    monkeypatch.setenv("CLAUDE_PLUGIN_DATA", str(tmp_path / "explicit"))
    assert runtime._data_dir(root) == ((tmp_path / "explicit").resolve(), "plugin")


def test_paths_outside_a_plugin_cache_are_not_inferred(tmp_path: Path, no_plugin_env: None) -> None:
    root = tmp_path / "checkout" / "polish-seo-skill"
    (root / ".claude-plugin").mkdir(parents=True)
    (root / ".claude-plugin" / "plugin.json").write_text("{}", encoding="utf-8")
    (root / ".git").mkdir()
    assert runtime._cache_install_data_dir(root) is None
    assert runtime._data_dir(root) == (root, "manual")


def test_child_scripts_get_the_inferred_plugin_variables(tmp_path: Path, no_plugin_env: None) -> None:
    root = _cache_install(tmp_path)
    env = runtime._safe_env(runtime._status(root))
    assert env["CLAUDE_PLUGIN_ROOT"] == str(root)
    assert env["CLAUDE_PLUGIN_DATA"] == str(runtime._data_dir(root)[0])


@pytest.mark.skipif(sys.platform == "win32", reason="bash launcher; Windows uses install.ps1 and the same runtime.py")
def test_launcher_runs_from_a_plain_shell_after_setup(tmp_path: Path) -> None:
    root = _cache_install(tmp_path)
    shutil.copy2(ROOT / "scripts" / "seo-pl", root / "scripts" / "seo-pl")
    shutil.copy2(ROOT / "scripts" / "runtime.py", root / "scripts" / "runtime.py")
    (root / "scripts" / "render_page.py").write_text(
        "import os\nprint(os.environ['CLAUDE_PLUGIN_DATA'])\n", encoding="utf-8")

    # What `/seo-pl setup` leaves in the plugin data directory.
    data = tmp_path / ".claude" / "plugins" / "data" / "seo-pl-digicyfr-polish-seo"
    venv_python = data / ".venv" / "bin" / "python"
    venv_python.parent.mkdir(parents=True)
    venv_python.symlink_to(sys.executable)
    expected = runtime._expected(root)
    (data / "runtime-state.json").write_text(json.dumps(expected), encoding="utf-8")

    env = {k: v for k, v in os.environ.items()
           if k not in ("CLAUDE_PLUGIN_ROOT", "CLAUDE_PLUGIN_DATA", "SEO_PL_DATA_DIR")}
    env["SEO_PL_PYTHON"] = sys.executable
    out = subprocess.run(["bash", str(root / "scripts" / "seo-pl"), "run", "render_page.py"],
                         capture_output=True, text=True, env=env, timeout=60)
    assert out.returncode == 0, out.stderr
    assert "not ready" not in out.stderr
    assert Path(out.stdout.strip()).resolve() == data.resolve()
