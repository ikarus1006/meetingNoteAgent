#!/usr/bin/env python3
"""
HISTORY.md의 '커밋 히스토리' 섹션을 git log 기준으로 자동 생성·갱신한다.
프로젝트 루트에서 실행: python scripts/update_history_from_git.py
"""

import re
import subprocess
import sys
from pathlib import Path

# 프로젝트 루트 (스크립트 기준 상위 디렉터리)
ROOT = Path(__file__).resolve().parent.parent
HISTORY_PATH = ROOT / "HISTORY.md"
MARKER_BEGIN = "<!-- BEGIN_GIT_HISTORY -->"
MARKER_END = "<!-- END_GIT_HISTORY -->"


def run_git_log(max_count: int = 50) -> str:
    """git log --format 한 줄 + 변경 파일 요약 반환."""
    cmd = [
        "git", "log",
        "--format=%h|%ad|%s",
        "--date=short",
        f"-n{max_count}",
        "--name-only",
    ]
    result = subprocess.run(
        cmd,
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=False,
    )
    if result.returncode != 0:
        return ""
    return result.stdout or ""


def parse_git_log(raw: str) -> list[dict]:
    """git log 출력을 파싱해 [{hash, date, subject, files}, ...] 리스트로 반환."""
    blocks = raw.strip().split("\n\n")
    entries = []
    for block in blocks:
        lines = block.strip().split("\n")
        if not lines:
            continue
        first = lines[0]
        if "|" not in first:
            continue
        parts = first.split("|", 2)
        if len(parts) < 3:
            continue
        h, date, subject = parts[0].strip(), parts[1].strip(), parts[2].strip()
        files = [ln.strip() for ln in lines[1:] if ln.strip() and not ln.startswith("|")]
        entries.append({"hash": h, "date": date, "subject": subject, "files": files})
    return entries


def format_commit_section(entries: list[dict]) -> str:
    """커밋 목록을 HISTORY.md용 마크다운 문자열로 포맷."""
    if not entries:
        return "*(커밋이 없거나 스크립트 미실행 시 비어 있음)*\n"
    lines = []
    for e in entries:
        lines.append(f"### [{e['date']}] `{e['hash']}` {e['subject']}")
        if e["files"]:
            # 파일이 많으면 최대 10개만 나열
            shown = e["files"][:10]
            files_str = ", ".join(shown)
            if len(e["files"]) > 10:
                files_str += f", ... 외 {len(e['files']) - 10}개"
            lines.append(f"- **파일:** {files_str}")
        lines.append("")
    return "\n".join(lines).strip() + "\n"


def read_history() -> str:
    """HISTORY.md 전체 내용 읽기."""
    if not HISTORY_PATH.exists():
        return ""
    return HISTORY_PATH.read_text(encoding="utf-8")


def replace_between_markers(content: str, new_body: str) -> str:
    """MARKER_BEGIN ~ MARKER_END 사이만 new_body로 교체."""
    pattern = re.compile(
        re.escape(MARKER_BEGIN) + r".*?" + re.escape(MARKER_END),
        re.DOTALL,
    )
    replacement = f"{MARKER_BEGIN}\n\n{new_body}\n\n{MARKER_END}"
    if pattern.search(content):
        return pattern.sub(replacement, content, count=1)
    # 마커가 없으면 파일 끝에 섹션 추가
    return content.rstrip() + "\n\n" + replacement + "\n"


def main() -> int:
    if not (ROOT / ".git").exists():
        print("fatal: .git이 없습니다. 프로젝트 루트에서 실행하세요.", file=sys.stderr)
        return 1
    raw = run_git_log()
    entries = parse_git_log(raw)
    body = format_commit_section(entries)
    content = read_history()
    if not content:
        print("fatal: HISTORY.md를 찾을 수 없습니다.", file=sys.stderr)
        return 1
    updated = replace_between_markers(content, body)
    HISTORY_PATH.write_text(updated, encoding="utf-8")
    print(f"HISTORY.md 커밋 히스토리 갱신 완료 (총 {len(entries)}개 커밋 반영)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
