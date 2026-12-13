#!/usr/bin/env python3
"""Kiểm tra vệ sinh repo nhóm: không PDF, không dữ liệu thô, không khoá bí mật, không lời giải
của giảng viên; có AGENTS.md, chính sách AI và .gitignore đủ luật chặn. Chỉ dùng thư viện chuẩn,
không cần `python run.py setup`."""
import argparse, re, subprocess, sys
from pathlib import Path

REQUIRED = ["AGENTS.md", "docs/AI_POLICY.md", ".gitignore"]
# Định dạng tài liệu toàn văn và dữ liệu thô thường gặp; dữ liệu sạch để ở data/processed/*.csv.
BLOCKED_SUFFIXES = {
    ".pdf": "tài liệu PDF (bài báo, sách, slide) không đưa vào repo",
    ".dcm": "ảnh DICOM là dữ liệu thô", ".nii": "ảnh NIfTI là dữ liệu thô",
    ".edf": "tín hiệu EDF là dữ liệu thô", ".bdf": "tín hiệu BDF là dữ liệu thô",
    ".dat": "tệp WFDB/nhị phân là dữ liệu thô", ".hea": "tệp WFDB là dữ liệu thô",
    ".mat": "tệp MATLAB là dữ liệu thô", ".sav": "tệp SPSS là dữ liệu thô",
    ".dta": "tệp Stata là dữ liệu thô", ".sas7bdat": "tệp SAS là dữ liệu thô",
    ".zip": "tệp nén thường chứa dữ liệu thô", ".7z": "tệp nén thường chứa dữ liệu thô",
    ".rar": "tệp nén thường chứa dữ liệu thô", ".tgz": "tệp nén thường chứa dữ liệu thô",
}
DOUBLE_SUFFIXES = {".nii.gz": "ảnh NIfTI là dữ liệu thô", ".tar.gz": "tệp nén thường chứa dữ liệu thô"}
SECRET_NAMES = re.compile(r"(^|/)(\.env(\..+)?|id_rsa|id_ed25519|[^/]+\.(key|pem|p12|pfx))$", re.I)
SOLUTION_PATH = re.compile(r"(^|/)instructor/|solution[_-]?guide|loi[_-]?giai|lời[ _-]?giải|dap[_-]?an|đáp[ _-]?án", re.I)
SOLUTION_HEADING = re.compile(r"^#\s*Mẫu đáp án", re.M)
GITIGNORE_RULES = {
    "PDF": re.compile(r"^\*\.(pdf|\[pP\]\[dD\]\[fF\])$", re.M),
    "dữ liệu thô": re.compile(r"^/?data/raw/\*$", re.M),
}
SKIP_DIRS = {".venv", ".git", "__pycache__", ".pytest_cache", "export"}


def project_files(root):
    """Tệp đã theo dõi và tệp mới chưa bị .gitignore chặn; ngoài Git thì mọi tệp."""
    if (root / ".git").exists():
        out = subprocess.run(["git", "-C", str(root), "ls-files", "-co", "--exclude-standard", "-z"],
                             capture_output=True, check=True).stdout
        return sorted({n for n in out.decode("utf-8").split("\0") if n and (root / n).is_file()})
    return sorted(p.relative_to(root).as_posix() for p in root.rglob("*")
                  if p.is_file() and not SKIP_DIRS & set(p.relative_to(root).parts))


def blocked_reason(rel):
    low = rel.lower()
    for suf, why in DOUBLE_SUFFIXES.items():
        if low.endswith(suf):
            return why
    return BLOCKED_SUFFIXES.get(Path(low).suffix)


def check(root):
    errors = [f"thiếu {f}" for f in REQUIRED if not (root / f).is_file()]
    gi = (root / ".gitignore").read_text(encoding="utf-8") if (root / ".gitignore").is_file() else ""
    errors += [f".gitignore thiếu luật chặn {name}" for name, pat in GITIGNORE_RULES.items() if gi and not pat.search(gi)]
    for rel in project_files(root):
        if rel.startswith("data/raw/") and Path(rel).name != ".gitkeep":
            errors.append(f"{rel}: dữ liệu thô không đưa vào repo")
        elif why := blocked_reason(rel):
            errors.append(f"{rel}: {why}")
        if SECRET_NAMES.search(rel):
            errors.append(f"{rel}: tệp khoá hoặc biến môi trường bí mật")
        if SOLUTION_PATH.search(rel):
            errors.append(f"{rel}: giống tài liệu lời giải của giảng viên")
        elif rel.endswith(".md"):
            try:
                if SOLUTION_HEADING.search((root / rel).read_text(encoding="utf-8")):
                    errors.append(f"{rel}: giống tài liệu lời giải của giảng viên")
            except UnicodeDecodeError:
                pass
    return errors


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--root", default=".")
    a = ap.parse_args()
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8", errors="replace")
    errors = check(Path(a.root).resolve())
    if not errors:
        print("[ĐẠT] Vệ sinh repo: không có PDF, dữ liệu thô, khoá bí mật hay lời giải; đủ AGENTS.md, chính sách AI, .gitignore")
        return 0
    print("[LỖI] Vệ sinh repo")
    for e in errors:
        print(f"    - {e}")
    print("    Cách sửa: xoá tệp khỏi repo bằng `git rm --cached <tệp>` (tệp vẫn còn trên máy), giữ luật trong .gitignore;"
          " khoá bí mật phải thu hồi trước; xem docs/FAQ.md và AGENTS.md")
    return 1


if __name__ == "__main__":
    sys.exit(main())
