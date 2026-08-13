"""Direct tests for Python phase module exports/constants."""

from __future__ import annotations

from pathlib import Path
from types import SimpleNamespace

import desloppify.languages.python.phases as phases
import desloppify.languages.python.phases_runtime as phases_runtime
from desloppify.engine.policy.zones import COMMON_ZONE_RULES, FileZoneMap


def test_python_phase_constant_shapes():
    assert isinstance(phases.PY_COMPLEXITY_SIGNALS, list)
    assert isinstance(phases.PY_GOD_RULES, list)
    assert "cli.py" in phases.PY_ENTRY_PATTERNS
    assert "__init__.py" in phases.PY_SKIP_NAMES


def test_python_phase_functions_are_callable():
    phase_funcs = [
        phases.phase_unused,
        phases.phase_structural,
        phases.phase_responsibility_cohesion,
        phases.phase_coupling,
        phases.phase_smells,
        phases.phase_mutable_state,
        phases.phase_layer_violation,
        phases.phase_dict_keys,
    ]
    for fn in phase_funcs:
        assert callable(fn)
    assert isinstance(Path("."), Path)


def test_python_structural_flat_dirs_use_only_scoring_zones(
    tmp_path,
    monkeypatch,
):
    files: list[str] = []
    for directory in ("src", "tests"):
        for index in range(20):
            relative = f"{directory}/file_{index}.py"
            path = tmp_path / relative
            path.parent.mkdir(exist_ok=True)
            path.write_text("value = 1\n", encoding="utf-8")
            files.append(relative)

    lang = SimpleNamespace(
        file_finder=lambda _path: files,
        large_threshold=500,
        complexity_threshold=20,
        complexity_map={},
        zone_map=FileZoneMap(files, COMMON_ZONE_RULES),
    )
    monkeypatch.setattr(
        phases_runtime.large_detector_mod,
        "detect_large_files",
        lambda *_args, **_kwargs: ([], len(files)),
    )
    monkeypatch.setattr(
        phases_runtime.complexity_detector_mod,
        "detect_complexity",
        lambda *_args, **_kwargs: ([], len(files)),
    )
    monkeypatch.setattr(phases_runtime, "extract_py_classes", lambda _path: [])
    monkeypatch.setattr(
        phases_runtime.gods_detector_mod,
        "detect_gods",
        lambda *_args, **_kwargs: ([], 0),
    )

    issues, potentials = phases_runtime.run_phase_structural(
        tmp_path,
        lang,
        complexity_signals=[],
        god_rules=[],
        log_fn=lambda _message: None,
    )

    flat_issues = [issue for issue in issues if issue["detector"] == "flat_dirs"]
    assert [Path(issue["file"]).name for issue in flat_issues] == ["src"]
    assert potentials["flat_dirs"] == 1
