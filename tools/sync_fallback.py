#!/usr/bin/env python3
"""data/dashboard.json → data/fallback.js 동기화

dashboard.json 한 곳만 고치고 이 스크립트를 실행하면, fetch 가 막히는 환경
(file:// 로 열기, 오프라인)에서도 같은 내용이 보이도록 스냅샷을 다시 만듭니다.

사용법:  python3 tools/sync_fallback.py
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "data" / "dashboard.json"
DST = ROOT / "data" / "fallback.js"

BANNER = """/* 자동 생성 파일 — 직접 고치지 마세요.
   원본: data/dashboard.json
   갱신: python3 tools/sync_fallback.py */
"""


def main() -> int:
    raw = SRC.read_text(encoding="utf-8")
    data = json.loads(raw)  # 문법 검증을 겸합니다
    body = json.dumps(data, ensure_ascii=False, indent=2)
    DST.write_text(BANNER + "window.DASHBOARD_DATA = " + body + ";\n", encoding="utf-8")
    print(f"fallback.js 동기화 완료 → {DST}")
    print(f"  kpi={len(data.get('kpis', []))} · 어린이집={len(data.get('daycare', {}).get('centers', []))}곳")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
