import json
from pathlib import Path

from evaluation_harness.runner import DEFAULT_CASES_DIR, load_case, run_suite


def test_default_cases_dir_resolves_to_repo_data_directory() -> None:
    assert DEFAULT_CASES_DIR.name == "evaluation-cases"
    assert DEFAULT_CASES_DIR.exists(), (
        f"Expected {DEFAULT_CASES_DIR} to exist — has data/evaluation-cases moved?"
    )


def test_loads_and_scores_the_committed_sample_case() -> None:
    case_path = DEFAULT_CASES_DIR / "case-001-iso27001-blocker.json"
    case = load_case(case_path)

    assert case.case_id == "case-001-iso27001-blocker"
    assert len(case.expected_requirements) == 2


def test_run_suite_reports_none_when_no_predictions_exist(tmp_path: Path) -> None:
    # An empty predictions dir is the expected state today — there is no
    # extractor yet. This asserts the harness degrades gracefully rather
    # than raising, which is what makes it safe to wire into CI now.
    results = run_suite(DEFAULT_CASES_DIR, tmp_path)

    assert results["case-001-iso27001-blocker"] is None


def test_run_case_with_inline_predictions(tmp_path: Path) -> None:
    case = load_case(DEFAULT_CASES_DIR / "case-001-iso27001-blocker.json")
    predictions_dir = tmp_path
    predictions_path = predictions_dir / f"{case.case_id}.json"
    predictions_path.write_text(
        json.dumps(
            [
                {
                    "requirementId": "REQ-017",
                    "type": "certification",
                    "mandatory": True,
                    "citationDocument": "conditions-of-participation.pdf",
                    "citationPage": 14,
                    "citationClause": "4.2(c)",
                }
            ]
        )
    )

    results = run_suite(DEFAULT_CASES_DIR, predictions_dir)
    metrics = results["case-001-iso27001-blocker"]

    assert metrics is not None
    assert metrics.recall == 0.5
