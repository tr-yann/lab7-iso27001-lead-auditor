from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_audit_documents_distinguish_internal_policy_from_dora_requirements():
    report = (ROOT / "04-operations/non-conformity-report_en.md").read_text(encoding="utf-8")
    assert "DORA does not establish a universal one-year retention period" in report
    assert "fictional training scenario" in report.lower()


def test_audit_methodology_distinguishes_passi_qualification():
    methodology = (ROOT / "02-architecture/audit-methodology_en.md").read_text(encoding="utf-8")
    assert "separate ANSSI qualification framework" in methodology
    assert "does not become a PASSI audit" in methodology
