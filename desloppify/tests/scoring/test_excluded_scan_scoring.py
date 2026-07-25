from __future__ import annotations

from desloppify.engine._scoring.detection import detector_stats_by_mode


def test_findings_excluded_from_the_current_scan_do_not_affect_scores() -> None:
    issues = {
        "structural::generated.js::large_file": {
            "id": "structural::generated.js::large_file",
            "detector": "structural",
            "file": "project/.generated/output.js",
            "status": "auto_resolved",
            "confidence": "high",
            "zone": "production",
            "excluded_from_scan": True,
            "detail": {},
        }
    }

    scores = detector_stats_by_mode("structural", issues, potential=1)

    assert scores == {
        "lenient": (1.0, 0, 0.0),
        "strict": (1.0, 0, 0.0),
        "verified_strict": (1.0, 0, 0.0),
    }
