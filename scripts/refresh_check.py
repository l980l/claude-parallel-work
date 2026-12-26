#!/usr/bin/env python3
"""모델 기준표를 갱신할 때인지 확인한다.

  refresh_check.py         TABLE(읽을 기준표)과 REFRESH(이유) 또는 OK를 출력
  refresh_check.py --done  갱신을 마쳤다고 기록
"""
import datetime
import json
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STATE = ROOT / ".state.json"
LOCAL = ROOT / "references" / "model-table.local.md"
DEFAULT = ROOT / "references" / "model-table.md"


def run(*cmd):
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=20)
        return r.stdout.strip() if r.returncode == 0 else ""
    except (OSError, subprocess.SubprocessError):
        return ""


def project():
    # 워크트리는 .git을 공유하므로 모두 같은 프로젝트로 센다.
    git_dir = run("git", "rev-parse", "--git-common-dir")
    return os.path.realpath(git_dir or os.getcwd())


def load():
    try:
        s = json.loads(STATE.read_text(encoding="utf-8"))
        return s if isinstance(s, dict) else {}
    except (OSError, ValueError):
        return {}


def save(state):
    tmp = STATE.with_name(".state.json.tmp")
    tmp.write_text(json.dumps(state, ensure_ascii=False, indent=1), encoding="utf-8")
    os.replace(tmp, STATE)


def main():
    state, here, today = load(), project(), datetime.date.today().isoformat()
    m = re.search(r"\d+(\.\d+)+", run("claude", "--version"))
    version = m.group(0) if m else ""
    projects = state.get("projects", [])

    if "--done" in sys.argv[1:]:
        save({"version": version or state.get("version", ""), "refreshed": today,
              "projects": sorted(set(projects) | {here})})
        print("기록함")
        return

    print(f"TABLE {LOCAL if LOCAL.exists() else DEFAULT}")
    updated = bool(version) and version != state.get("version")
    if state and updated:
        print(f"REFRESH Claude 업데이트: {state.get('version') or '?'} -> {version}")
    elif here not in projects:
        if state.get("refreshed") == today:
            # 오늘 같은 버전에서 이미 비교했으면 결과가 같으므로 다시 쓴다.
            save({**state, "projects": sorted(set(projects) | {here})})
            print("OK 오늘 이미 갱신함")
        else:
            print("REFRESH 이 프로젝트에서 처음 사용")
    else:
        print("OK")


if __name__ == "__main__":
    main()
