"""Mức tối thiểu cho repo nhóm: AGENTS.md, chính sách AI, .gitignore, bộ kiểm vệ sinh repo."""
import subprocess, sys
from conftest import ROOT

SCRIPT = "scripts/check_hygiene.py"


def run(root):
    r = subprocess.run([sys.executable, str(root / SCRIPT), "--root", str(root)], capture_output=True)
    return r.returncode, r.stdout.decode("utf-8", "replace") + r.stderr.decode("utf-8", "replace")


def git(root, *args):
    return subprocess.run(["git", "-C", str(root), *args], capture_output=True)


def git_init(root):
    git(root, "init", "-q")
    git(root, "add", "-A")


def test_template_passes(blank):
    code, out = run(blank)
    assert code == 0, out


def test_agents_and_ai_policy_present():
    agents = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
    assert "docs/AI_POLICY.md" in agents
    policy = (ROOT / "docs/AI_POLICY.md").read_text(encoding="utf-8")
    for need in ("Hỗ trợ có ghi chép", "Nghĩa vụ kiểm chứng", "Công bố sử dụng AI", "AI không thể là tác giả"):
        assert need in policy, need
    assert (ROOT / "CLAUDE.md").read_text(encoding="utf-8").strip() == "@AGENTS.md"


def test_gitignore_blocks_pdf_and_raw_data(blank):
    git_init(blank)
    for path in ("bai_bao.pdf", "reports/SLIDES.PDF", "data/raw/benh_nhan.csv", "data/anh/scan.dcm",
                 "data/tin_hieu.edf", "data/nifti/t1.nii.gz", "data/tai_ve.zip"):
        assert git(blank, "check-ignore", "-q", path).returncode == 0, path
    for path in ("data/processed/sach.csv", "data/raw/.gitkeep", "reports/final_report.md"):
        assert git(blank, "check-ignore", "-q", path).returncode == 1, path


def test_tracked_pdf_fails_ignored_pdf_passes(blank):
    (blank / "reports/bai_bao.pdf").write_bytes(b"%PDF-1.7")
    git_init(blank)
    assert run(blank)[0] == 0  # bị .gitignore chặn, chưa vào repo
    git(blank, "add", "-f", "reports/bai_bao.pdf")
    code, out = run(blank)
    assert code == 1 and "reports/bai_bao.pdf" in out, out


def test_raw_data_fails(blank):
    (blank / "data/raw/benh_nhan.csv").write_text("id,tuoi\n1,40\n", encoding="utf-8")
    code, out = run(blank)
    assert code == 1 and "data/raw/benh_nhan.csv" in out, out


def test_raw_format_outside_raw_fails(blank):
    (blank / "data/processed/scan.dcm").write_bytes(b"DICM")
    code, out = run(blank)
    assert code == 1 and "scan.dcm" in out, out


def test_secret_file_fails(blank):
    (blank / ".env").write_text("TOKEN=x\n", encoding="utf-8")
    code, out = run(blank)
    assert code == 1 and ".env" in out, out


def test_instructor_solution_fails(blank):
    (blank / "docs/SOLUTION_GUIDE_ch3.md").write_text("# x\n", encoding="utf-8")
    assert run(blank)[0] == 1
    (blank / "docs/ghi_chu.md").write_text("# Mẫu đáp án case study\n", encoding="utf-8")
    (blank / "docs/SOLUTION_GUIDE_ch3.md").unlink()
    code, out = run(blank)
    assert code == 1 and "docs/ghi_chu.md" in out, out


def test_missing_agents_or_policy_fails(blank):
    (blank / "AGENTS.md").unlink()
    code, out = run(blank)
    assert code == 1 and "AGENTS.md" in out, out


def test_gitignore_rule_removed_fails(blank):
    p = blank / ".gitignore"
    p.write_text(p.read_text(encoding="utf-8").replace("*.[pP][dD][fF]\n", ""), encoding="utf-8")
    code, out = run(blank)
    assert code == 1 and ".gitignore" in out, out


def test_run_py_hygiene_needs_no_setup():
    r = subprocess.run([sys.executable, str(ROOT / "run.py"), "hygiene"], capture_output=True, cwd=ROOT)
    assert r.returncode == 0, r.stdout.decode("utf-8", "replace") + r.stderr.decode("utf-8", "replace")
