"""Detector policy sets used by zone classification."""

SKIP_ALL_DETECTORS = frozenset(
    {
        "unused",
        "logs",
        "exports",
        "deprecated",
        "structural",
        "boilerplate_duplication",
        "props",
        "smells",
        "react",
        "dupes",
        "single_use",
        "orphaned",
        "coupling",
        "facade",
        "naming",
        "patterns",
        "cycles",
        "flat_dirs",
        "responsibility_cohesion",
        "dict_keys",
        "test_coverage",
        "security",
    }
)

TEST_SKIP_DETECTORS = {
    "boilerplate_duplication",
    "dupes",
    "single_use",
    "orphaned",
    "coupling",
    "facade",
    "dict_keys",
    "test_coverage",
    "security",
    "private_imports",
    "responsibility_cohesion",
}

CONFIG_SKIP_DETECTORS = {
    "boilerplate_duplication",
    "smells",
    "structural",
    "dupes",
    "naming",
    "single_use",
    "orphaned",
    "coupling",
    "facade",
    "dict_keys",
    "test_coverage",
    "security",
    "responsibility_cohesion",
}

SCRIPT_SKIP_DETECTORS = {"coupling", "single_use", "orphaned", "facade"}
