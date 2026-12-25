#!/usr/bin/env python3
"""2026-12-26(토) 비서실 대시보드 일일 갱신 패치.

dashboard.json 을 읽어 오늘 확인한 값으로 갱신합니다.
실행: python3 tools/patch_2026_12_26.py && python3 tools/sync_fallback.py
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "data" / "dashboard.json"


def main() -> int:
    data = json.loads(SRC.read_text(encoding="utf-8"))

    # ---------- meta ----------
    meta = data["meta"]
    meta["updatedAt"] = "2026-12-26T07:58:00+09:00"
    meta["updatedDateLabel"] = "2026년 12월 26일 (토)"
    meta["updatedTimeLabel"] = "07:58"
    meta["sourceNote"] = (
        "2026-12-26 07:11~07:58 직접 점검 — 티스토리 79건(오늘 정기 발행은 3일 연속 발행 직전 캡차로 미발행) · "
        "운영 사이트 5곳(사주 오늘 자 05:30 반영) · Search Console·AdSense·GA4 조회 · "
        "어린이집 11곳(12-25 수치) · 한파주의보 맑음 -13~-6℃ · 한성백제박물관 실내 코스"
    )

    # ---------- kpis ----------
    kpis = {k["id"]: k for k in data["kpis"]}
    kpis["blog"]["value"] = "79"
    kpis["blog"]["sub"] = "색인 103건 · 노출 417회 · 방문 535명(12-26 확인)"
    kpis["sites"]["sub"] = "5곳 모두 200 정상 · 사주 운세 오늘 자 05:30 반영"
    kpis["daycare"]["sub"] = "명일로 9곳 · 진황도로 2곳 · 대기 621명"
    kpis["naver"]["sub"] = "12-03 확인 기준 · 조회 23일 차단"
    kpis["schedule"]["sub"] = "06:30 브리핑 · 07:25 티스토리 캡차 대기(3일 연속) · 22:30 손목닥터"

    # ---------- blog ----------
    blog = data["blog"]
    blog["totalPosts"] = 79
    blog["latest"] = {
        "date": "2026-12-25T08:15:17+09:00",
        "dateLabel": "2026.12.25 08:15",
        "title": "SCHD 2026년 4분기 배당금 0.2798달러 역대 최대: 배당수익률 3.03%·1억 세후 배당금·VYM·JEPQ 비교",
        "url": "https://tokenpilot.tistory.com/82",
        "category": "미국 주식",
        "series": "별도 경로",
        "verified": "RSS 제목·발행 시각(08:15:17)·sitemap(/82) 확인",
    }

    stats = {s["label"]: s for s in blog["stats"]}
    stats["누적 발행"]["value"] = "79"
    stats["누적 발행"]["hint"] = "2026-12-26 07:11 기준 · 12-25 08:15 별도 경로(/82) 포함 · 12-26 정기 실행은 발행 직전 캡차로 미발행"
    stats["누적 발행"]["trend"] = "up"
    stats["색인된 페이지"]["value"] = "103"
    stats["색인된 페이지"]["hint"] = "미색인 18건 · 12-21 갱신 보고서(12-26 확인)"
    stats["검색 노출"]["value"] = "417"
    stats["검색 노출"]["hint"] = "최근 3개월(11/16~12/23) · 클릭 5 · CTR 1.2%"
    stats["검색 노출"]["trend"] = "up"
    stats["평균 순위"]["value"] = "12.5"
    stats["평균 순위"]["hint"] = "최근 3개월 (12-25 12.5 → 12.5 유지)"
    stats["평균 순위"]["trend"] = "flat"
    stats["GA4 활성 사용자"]["value"] = "535"
    stats["GA4 활성 사용자"]["hint"] = "최근 28일 · 07:26~07:28 조회(7일 306명·조회 315회)"
    stats["GA4 활성 사용자"]["trend"] = "up"

    blog["indexing"]["indexed"] = 103
    blog["indexing"]["notIndexed"] = 18
    blog["indexing"]["reportUpdated"] = "2026-12-21"
    blog["indexing"]["previous"] = {"indexed": 93, "notIndexed": 16, "label": "12-18 보고서"}
    blog["indexing"]["reasons"] = [
        {"label": "발견됨 - 색인 안 됨", "count": 7},
        {"label": "대체 페이지(정규 태그)", "count": 5},
        {"label": "robots.txt 차단", "count": 3},
        {"label": "크롤링됨 - 색인 안 됨", "count": 2},
        {"label": "기타 4xx", "count": 1},
    ]
    blog["indexing"]["note"] = (
        "12-21 갱신 보고서에서 색인 103건·미색인 18건으로 늘었습니다(12-18 보고서 93·16 → 색인 +10·미색인 +2, "
        "12-18 이후 첫 갱신). 미색인 사유는 발견됨-색인 안 됨 7·대체 페이지(정규 태그) 5·robots.txt 차단 3·"
        "크롤링됨-색인 안 됨 2·기타 4xx 1이고, 12-26 07:26 조회에서도 같은 값이었습니다."
    )

    sc = blog["searchConsole"]
    sc["period"] = "최근 3개월 (2026-11-16 ~ 12-23 데이터)"
    sc["clicks"] = 5
    sc["impressions"] = 417
    sc["ctr"] = "1.2%"
    sc["avgPosition"] = 12.5
    sc["topQueries"] = [
        {"query": "델 실적발표 시간", "clicks": 1, "impressions": 4},
        {"query": "델 실적발표일", "clicks": 0, "impressions": 24},
        {"query": "델 실적 발표 시간", "clicks": 0, "impressions": 6},
        {"query": "마이크론 실적 발표 시간", "clicks": 0, "impressions": 6},
        {"query": "dell 실적 발표 시간", "clicks": 0, "impressions": 5},
        {"query": "업비트 상장빔", "clicks": 0, "impressions": 5},
        {"query": "브로드컴 실적발표 시간", "clicks": 0, "impressions": 4},
        {"query": "오라클 실발 날짜", "clicks": 0, "impressions": 3},
        {"query": "브로드컴 실적 발표 시간", "clicks": 0, "impressions": 3},
        {"query": "dell 실적발표일", "clicks": 0, "impressions": 3},
    ]
    sc["note"] = (
        "12-26 07:26 조회: 최근 3개월 노출 417·클릭 5·CTR 1.2%·평균 12.5위 — 12-25(411·5·1.2%·12.5)보다 "
        "노출 +6, 클릭·CTR·평균 순위는 변동 없습니다. 데이터 구간이 12/23까지로 하루 늘었습니다. "
        "상위 검색어는 23행 그대로이고 델 실적발표 시간(클릭 1·노출 4)·델 실적발표일(24) 등입니다."
    )

    ga = blog["ga4"]
    ga["property"] = "EZInvestDaily · 12-26 조회"
    ga["last28"] = {"activeUsers": 535, "views": 661, "sessions": None, "organic": None, "direct": None}
    ga["last7"] = {"activeUsers": 306, "views": 315, "sessions": None, "organic": None, "direct": None}
    ga["note"] = (
        "12-26 07:26~07:28 GA4 정상 로딩. 최근 28일 활성 535명(+710.6%)·이벤트 2.4K(+295.1%)·조회 661회"
        "(+216.3%)(12-25 499·2.3K·637 → 활성 +36·조회 +24), 최근 7일 활성 306명(+123.4%)·이벤트 1.2K"
        "(+98.5%)·조회 315회(+90.9%)(12-25 271·1.1K·288 → 활성 +35·조회 +27). 7일 국가 미국 67·한국 41·"
        "독일 37·네덜란드 28·폴란드 26·인도 23·영국 20, 도시 프랑크푸르트 29·바르샤바 25·서울 24·"
        "스기나미 17·산타클라라 10·런던 8·부쿠레슈티 7. 세션 채널 Direct 282·Organic Search 26·Referral 1·"
        "Organic Social 0, 소스 (direct)/(none) 282·daum/organic 25·suimsoft-lab.github.io/referral 1·"
        "google/organic 1·t.co 0·bing/organic 0. 7일 조회 상위: EZInvestDaily 7, 블로그 소개 & 문의 7, "
        "편집 원칙 6, 마이크론 실적 2, 네이버·두나무 합병 1. GA4–Search Console 속성 연결은 계속 미연결입니다."
    )
    ga["stale"] = False
    ga["checkedAt"] = "2026-12-26 07:26"
    ga["status"] = "정상"

    ads = blog["adsense"]
    ads["status"] = "Needs attention · Low value content"
    ads["result"] = "12-22 17:59 KST 재심사 다시 미승인 — 추가 보강·재신청 여부 성학 님 결정 대기"
    ads["days"] = 13
    ads["since"] = "2026-12-13"
    ads["adsTxt"] = "Not applicable"
    ads["updated"] = "2026-12-22 17:59"
    ads["note"] = (
        "12-13 09:28 성학 님 지시로 고정 페이지·공지를 보강하고 재심사를 요청해 'Getting ready'로 돌아갔으나, "
        "12-22 17:59 KST에 'Needs attention · Low value content'로 다시 미승인 판정됐습니다(요청 후 13일 경과, "
        "이전 신청은 25일 소요). 12-26 07:28·07:50 재확인에서도 상태·Ads.txt(Not applicable)·마지막 업데이트"
        "(12-22 17:59)가 그대로입니다. 추가 보강 후 재신청할지는 성학 님 결정이 필요합니다. 같은 계정 사이트 "
        "6곳은 상태 변동이 없습니다."
    )
    for o in ads["others"]:
        if o["site"] == "naejipmaryeon.tistory.com":
            o["status"] = "Getting ready"
            o["adsTxt"] = "Not applicable"
            o["change"] = "12-02 이후 동일"

    blog["recentPosts"] = [
        {
            "date": "2026.12.25",
            "title": "SCHD 2026년 4분기 배당금 0.2798달러 역대 최대: 배당수익률 3.03%·1억 세후 배당금·VYM·JEPQ 비교",
            "url": "https://tokenpilot.tistory.com/82",
            "category": "미국 주식",
            "source": "12-25 08:15 별도 경로",
        },
        {
            "date": "2026.12.24",
            "title": "미국 11월 PCE 물가 3.8%·근원 3.4%(3년 최고): 1월 금리인상 확률 85%인데 뉴욕증시가 오른 이유",
            "url": "https://tokenpilot.tistory.com/81",
            "category": "미국 주식",
            "source": "12-24 08:17 별도 경로",
        },
        {
            "date": "2026.12.23",
            "title": "엔비디아 주가 4.6% 하락 이유: S&P 신용등급 AA- 강등과 미국 반도체 수출통제법(S. 6088) 통과, 트럼프 거부권 변수 정리",
            "url": "https://tokenpilot.tistory.com/80",
            "category": "미국 주식",
            "source": "12-23 08:18 별도 경로",
        },
        {
            "date": "2026.12.23",
            "title": "비트코인 4만8천달러 돌파…앤트로픽 양자 연구에 숏 스퀴즈, 23일 PCE·25일 옵션 만기",
            "url": "https://tokenpilot.tistory.com/79",
            "category": "코인 뉴스",
            "source": "12-23 07:15 정기 실행",
        },
        {
            "date": "2026.12.22",
            "title": "비트코인 4만5천달러 회복…10년물 5%·유가 90달러에 밀렸다가 반등, 23일 PCE와 25일 옵션 만기",
            "url": "https://tokenpilot.tistory.com/78",
            "category": "코인 뉴스",
            "source": "12-22 12:08 정기 실행(로그인 복구 후)",
        },
        {
            "date": "2026.12.22",
            "title": "알파벳(구글) 주가 4거래일 10.5% 급등 이유: 제미나이 헬륨 AI 비용 3분의 1 혁신과 앤트로픽 대비 경쟁력 정리",
            "url": "https://tokenpilot.tistory.com/77",
            "category": "미국 주식",
            "source": "12-22 08:16 별도 작업",
        },
        {
            "date": "2026.12.21",
            "title": "2026 미국 주식 양도소득세 매도 마감일은 12월 29일: 한국시간 기준·250만원 공제·손익통산 절세 전략 총정리",
            "url": "https://tokenpilot.tistory.com/76",
            "category": "미국 주식",
            "source": "12-21 08:17 별도 작업",
        },
        {
            "date": "2026.12.20",
            "title": "2026 미국 증시 크리스마스 휴장일·조기폐장 시간(한국시간): 11월 PCE·3분기 GDP 발표일과 산타랠리 일정 정리",
            "url": "https://tokenpilot.tistory.com/75",
            "category": "미국 주식",
            "source": "12-20 08:17 별도 작업",
        },
    ]

    blog["notices"] = [
        "Search Console·AdSense는 2026-12-26 07:26~07:50에 Google 계정으로 직접 확인했습니다. 티스토리 노출·클릭·평균 순위는 최근 3개월(11/16~12/23) 값이고, 색인 수치는 12/21 갱신 보고서(103/18) 기준입니다. 사이트 3곳의 노출·클릭은 최근 3개월(9/24~12/23) 값이고, 색인 수치는 12/21 갱신 보고서 기준입니다.",
        "AdSense: tokenpilot.tistory.com은 12-13 09:28 재심사 요청 후 12-22 17:59 KST에 'Needs attention · Low value content'로 다시 미승인 판정됐습니다(요청 후 13일 경과, Ads.txt Not applicable). 12-26 07:28·07:50 재확인도 변동 없음. 추가 보강·재신청 여부는 성학 님 결정이 필요합니다. 같은 계정 사이트 6곳 중 승인(Ready)된 곳은 아직 없고 naejipmaryeon.tistory.com만 'Getting ready'입니다.",
        "GA4: 12-26 07:26~07:50 조회 — 정상 로딩. EZInvestDaily는 최근 28일 활성 535명·조회 661회(7일 306명·315회)로 12-25(499·637 / 271·288)보다 늘었습니다. 반면 onulmaumtarot.kr는 28일 활성 381명·조회 840회인데 7일 활성 0명·조회 0회(12-25 1명·1회 → 0)로 최근 7일 유입·조회가 완전히 끊겼습니다(GA4 이상 감지 카드도 12-07 사용자 급감을 표시). sajulens.kr은 12-18 PR #4로 사이트에 GA4 태그가 추가됐지만 이 계정의 GA4 계정·속성 어디에도 사주렌즈 웹 속성·스트림이 없어 수치가 잡히지 않습니다. pickmind.kr·amirer21.github.io·eu-spoon.vercel.app은 이 계정에 GA4 속성이 없습니다.",
        "Search Console은 onulmaumtarot.kr·sajulens.kr·pickmind.kr 3곳만 소유권이 확인돼 있고(3개월 클릭 185·노출 4,148·평균 11.2 / 18·161·18.7 / 39·105·22.8), amirer21.github.io는 속성 목록에는 있으나 12-26 조회에서도 '접근 권한 없음'이었습니다. eu-spoon.vercel.app은 속성 목록에 없습니다.",
        "누적 79건은 12-25 08:15:17 별도 경로(/82, 미국 주식 · SCHD 4분기 배당금)가 더해진 수입니다(게시글 79개, sitemap 최대 /82, sitemap 91개). 12-26 07:00 정기 실행은 로그인·원고 입력·자동저장(07:25:59)까지 마쳤으나 공개 발행 직전 DKAPTCHA 지도 캡차로 미발행됐습니다(3일 연속, 원고 work/2026-12-26/ 보존).",
        "sajulens.kr/fortune/daily/는 12-26 07:43 조회에서 '2026년 12월 26일 (토) 갑술(甲戌)일' 자가 정상 반영돼 있었습니다. Daily fortune rebuild 정기 실행(run 51843823540)이 05:30:31~05:31:38 KST에 성공했습니다(예정 00:15보다 약 5시간 15분 지연). 지시대로 수동 재빌드는 하지 않았습니다. 12-26 01~02시 KST에 saju-web #7(GA4 login_complete)·#8(모바일 결제 실패 메시지·포트원 오류 로그)·#9(KCP 승인 전 결제 임시 중지)가 병합·Worker 배포됐고, maum-tarot #7(결제 임시 중지 스위치)도 병합됐으나 Vercel 환경변수 적용 여부는 미확인입니다. saju-web #5·maum-tarot #4(셀프 환불)는 계속 draft 미머지입니다.",
    ]

    # ---------- websites ----------
    websites = blog["websites"]
    websites["checkedAt"] = "2026-12-26 07:43"
    websites["summary"] = {"total": 5, "online": 5, "avgMs": 412}
    websites["note"] = (
        "접속 상태·응답 속도는 2026-12-26 07:43 KST에 직접 조회한 값이고(리다이렉트 포함·1회 측정), "
        "Google 검색(Search Console)·애드센스·GA4도 같은 날 07:26~07:50에 Google 계정으로 직접 확인했습니다. "
        "노출·클릭·평균 순위는 최근 3개월(티스토리는 11/16~12/23 데이터, 사이트는 9/24~12/23) 값이고, "
        "색인 수치는 12/21 갱신 보고서 기준입니다. "
        "5곳 모두 HTTP 200으로 응답했고 sajulens.kr의 오늘의 운세는 05:30:31~05:31:38 정기 재빌드 성공으로 "
        "12-26(토) 갑술(甲戌)일 자로 반영됐습니다(예정 00:15보다 약 5시간 15분 늦음). "
        "amirer21.github.io에는 12-25 08:13 PR #199(Claude MCP 이미지 전달 베타 가이드)가 병합·배포됐고, "
        "eu-spoon 마지막 푸시는 12-21 00:16, onulmaumtarot.kr은 12-26 01:59 PR #7(결제 임시 중지 스위치) 병합, "
        "sajulens.kr은 12-26 02:00 PR #9(결제 임시 중지)까지 #7·#8·#9 병합, pickmind.kr은 12-22 13:58 그대로입니다. "
        "onulmaumtarot.kr 185클릭·4,148노출·4.5%·11.2위(182·4,061·11.3에서 클릭 +3·노출 +87), "
        "sajulens.kr 18·161·11.2%·18.7위(구간 이동으로 19·170에서 클릭 1·노출 9 감소, 순위 1.1위 개선), "
        "pickmind.kr 39·105·37.1%·22.8위 그대로입니다. "
        "onulmaumtarot.kr GA4는 7일 활성 0명·조회 0회로 최근 7일 유입이 끊겼습니다. "
        "saju-web #5·maum-tarot #4 PR은 계속 draft 미머지입니다."
    )

    sites = {s["id"]: s for s in websites["sites"]}

    am = sites["amirer21"]
    am["status"] = 200
    am["ms"] = 169
    am["content"] = {
        "label": "최신 글",
        "title": "Claude MCP 이미지 전달 베타: 차트·스크린샷 연동 전 확인할 조건",
        "meta": "2026-12-25 08:13 푸시 · Pages 배포 성공",
        "url": "https://amirer21.github.io/ko/2026/ai/claude-mcp-tool-images-guide/",
    }
    am["github"] = {
        "push": "2026-12-25 08:13",
        "commit": "docs: add Claude MCP image delivery guide (#199)",
        "ci": "Pages 배포 성공",
        "ciTone": "green",
        "ciAt": "2026-12-25 08:15",
    }
    am["searchConsole"] = {
        "registered": False,
        "status": "미등록",
        "note": "속성은 목록에 있으나 12-26 조회에서도 '접근 권한 없음'(소유권 미인증)",
    }
    am["analytics"]["note"] = "이 사이트용 GA4 속성 없음(별도 계정 amirer21_github.io에는 '오늘의 마음 타로' 속성만 있음)"

    eu = sites["euspoon"]
    eu["status"] = 200
    eu["ms"] = 89
    eu["content"]["meta"] = "2026-12-26 07:43 확인 · 마지막 푸시 12-21 00:16"
    eu["github"] = {
        "push": "2026-12-21 00:16",
        "commit": "feat: manage and persist ingredient records",
        "ci": "Vercel 자동 배포",
        "ciTone": "slate",
        "ciAt": None,
    }

    ta = sites["tarot"]
    ta["status"] = 200
    ta["ms"] = 766
    ta["content"] = {
        "label": "콘텐츠",
        "title": "무료 연애 타로·오늘의 타로 메인 화면과 2027 신년 타로 상단 노출",
        "meta": "2026-12-26 07:43 확인 · 마지막 푸시 12-26 01:59(PR #7 결제 임시 중지 스위치 병합)",
        "url": "https://www.onulmaumtarot.kr/",
    }
    ta["github"] = {
        "push": "2026-12-26 01:59",
        "commit": "PR #7 결제 임시 중지 스위치(NEXT_PUBLIC_PAYMENTS_PAUSED) — Vercel 환경변수 설정 여부 미확인",
        "ci": "Vercel 자동 배포",
        "ciTone": "slate",
        "ciAt": None,
    }
    ta["searchConsole"] = {
        "registered": True,
        "property": "onulmaumtarot.kr",
        "period": "2026-09-24~12-23",
        "clicks": 185,
        "impressions": 4148,
        "ctr": "4.5%",
        "avgPosition": 11.2,
        "indexed": 133,
        "notIndexed": 94,
        "indexUpdated": "2026-12-21",
    }
    ta["analytics"] = {
        "status": "ok",
        "property": "maum-tarot",
        "activeUsers28d": 381,
        "activeUsers7d": 0,
        "views28d": 840,
        "views7d": 0,
        "views28dShort": False,
        "note": (
            "12-26 07:44~07:50 조회 — 28일 활성 381명(+42.2%)·조회 840회(-37.7%)·이벤트 3.2K(-16.6%), "
            "7일 활성 0명(-100%)·조회 0회(-100%)·이벤트 0회(12-25 392·866·3.3K / 1·1·3에서 7일 값이 0이 됐습니다). "
            "최근 7일간 유입·조회가 전혀 없고, GA4 이상 감지 카드도 12-07 사용자 급감을 표시합니다."
        ),
        "asOf": "2026-12-26 07:50 조회",
    }

    sa = sites["sajulens"]
    sa["status"] = 200
    sa["ms"] = 339
    sa["content"] = {
        "label": "운세",
        "title": "띠별 오늘의 운세 2026년 12월 26일 (토) 정상 반영 — 갑술(甲戌)일",
        "meta": "07:43 확인 · Daily fortune rebuild 05:30:31~05:31:38 성공(예정 00:15보다 약 5시간 15분 지연)",
        "url": "https://sajulens.kr/fortune/daily/",
    }
    sa["github"] = {
        "push": "2026-12-26 02:00",
        "commit": "PR #9 KCP 승인 전까지 결제 잠시 중지 (+#8 결제 오류 메시지·로그, #7 GA4 login_complete)",
        "ci": "12-26 05:31 정기 실행 성공 · 오늘 자 반영",
        "ciTone": "green",
        "ciAt": "2026-12-26 05:31",
    }
    sa["searchConsole"] = {
        "registered": True,
        "property": "sajulens.kr",
        "period": "2026-09-24~12-23",
        "clicks": 18,
        "impressions": 161,
        "ctr": "11.2%",
        "avgPosition": 18.7,
        "indexed": 27,
        "notIndexed": 39,
        "indexUpdated": "2026-12-21",
    }
    sa["analytics"] = {
        "status": "미연결",
        "note": "12-18 23:22 PR #4로 GA4 측정 태그가 사이트에 붙었지만(12-26 확인), 이 계정의 GA4 계정·속성 어디에도 사주렌즈 웹 속성·스트림이 없어 수치가 잡히지 않습니다.",
    }

    pi = sites["pickmind"]
    pi["status"] = 200
    pi["ms"] = 696
    pi["content"] = {
        "label": "콘텐츠",
        "title": "'PickMind 심리 테스트' 메인과 결산·연애 테스트 노출",
        "meta": "2026-12-26 07:43 확인 · 마지막 푸시 12-22 13:58(PR #3 머지)",
        "url": "https://pickmind.kr/",
    }
    pi["github"] = {
        "push": "2026-12-22 13:58",
        "commit": "PR #3 결과 화면 궁합 공유 강조·유입 상위 테스트 문구 개선 (+PR #2 새해 다짐 테스트)",
        "ci": "Actions 없음",
        "ciTone": "slate",
        "ciAt": None,
    }
    pi["searchConsole"] = {
        "registered": True,
        "property": "pickmind.kr",
        "period": "2026-09-24~12-23",
        "clicks": 39,
        "impressions": 105,
        "ctr": "37.1%",
        "avgPosition": 22.8,
        "indexed": 6,
        "notIndexed": 2,
        "indexUpdated": "2026-12-21",
    }

    # ---------- daycare ----------
    dc = data["daycare"]
    dc["checkedAt"] = "2026-12-25 11:38"
    dc["comparedTo"] = "2026-12-24"
    dc["summary"]["waitingTotal"] = 621
    dc["summary"]["note"] = (
        "0세반 정원에 여유가 있는 곳 6곳: 행복한(5자리, 단 전체 16/16 만실), 길동새순(3), "
        "구립둔촌·이루니키즈(각 2), 엔젤·구립둔촌푸르지오(각 1). 11곳 대기 합계는 621명(전일 621 → 변동 없음)."
    )
    waiting = {
        "엔젤어린이집": (32, 0),
        "구립둔촌어린이집": (205, 0),
        "사랑어린이집": (82, 0),
        "행복한어린이집": (15, 0),
        "예맘어린이집": (36, -1),
        "구립둔촌푸르지오어린이집": (87, 0),
        "길동새순어린이집": (18, 0),
        "구립길동어린이집": (64, 0),
        "이루니키즈어린이집": (81, 1),
        "아기랑놀이랑어린이집": (0, 0),
        "이큐어린이집": (1, 0),
    }
    for c in dc["centers"]:
        w, ch = waiting[c["name"]]
        c["total"]["waiting"] = w
        c["total"]["change"] = ch
    dc["note"] = (
        "12-25 11:38 점검(금요일)이 마지막 확인분입니다(오늘 12-26 11:30 회차는 실행 전). "
        "아이사랑 입소대기 신청 페이지의 지역 선택 위젯이 정상 작동해 서울특별시>강동구>명일로·진황도로로 직접 조회했고, "
        "정원·현원·대기·신학기 모집 인원을 모두 12-25 값으로 확인했습니다. "
        "11곳 모두 현원 변동이 없어 정보공시 0세반 재확인은 생략했고(엔젤 6/5·구립둔촌 6/4·사랑 9/9 만실·행복한 15/10·"
        "예맘 12/12 만실·둔촌푸르지오 6/5·길동새순 9/6·구립길동 6/6 만실·이루니키즈 6/4), "
        "대기 변동은 예맘 37→36(▼1)·이루니키즈 80→81(▲1)뿐이며 합계 621로 변동 없습니다. "
        "신학기 모집 인원은 11곳 모두 변동 없습니다. 행복한어린이집은 전체 16/16 만실 유지(0세반 15/10)입니다. "
        "대기 인원은 전체 연령 합산입니다."
    )

    # ---------- naver ----------
    nv = data["naver"]
    nv["lastChecked"] = "2026-12-03 19:01"
    nv["nextCheck"] = "오늘 19:00 회차 — 네이버 로그인이 막혀 있으면 다시 조회하지 못합니다"
    nv["blocked"]["days"] = 23
    nv["blocked"]["message"] = (
        "네이버 로그인 세션이 풀린 뒤 12-04부터 23일째 주문·리뷰 조회를 못 하고 있습니다. "
        "12-23 23:26 성학 님께서 영수증 보안 확인(해삼)을 마치셨지만 네이버가 '이 환경에서는 로그인할 수 없어요'로 "
        "로그인을 막았고, 일회용 번호 두 차례(23:28·23:30)가 거절된 뒤 QR 코드 로그인 화면에서 스캔 전 앱이 닫혀 "
        "멈춘 상태입니다. 시간 되실 때 말씀해 주시면 QR 코드를 새로 띄워 드리고, 로그인되면 밀린 내역을 바로 확인합니다."
    )
    nv["note"] = (
        "포인트 기준: 구매 3,000원 이상은 텍스트 리뷰 50원, 사진·동영상 리뷰 150원. 3,000원 미만 주문은 적립 안내가 없습니다. "
        "12-25 19:06 점검도 조회하지 못했고(QR 코드 로그인 스캔 전), 12-23 23:26 영수증 보안 확인은 통과했으나 "
        "네이버 환경 차단과 일회용 번호 거절로 로그인은 되지 않았습니다(마지막 성공 확인 12-03 19:01)."
    )

    # ---------- health ----------
    h = data["health"]
    h["date"] = "2026-12-26"
    h["dateLabel"] = "2026년 12월 26일 (토)"
    h["weather"] = {
        "place": "서울 강동구",
        "low": "-13℃",
        "high": "-6℃",
        "apparent": "-13℃ (체감 -18~-19℃, 06:22~06:25)",
        "precip": "강수확률 0%",
        "sunrise": "07:44",
        "sunset": "17:19",
        "summary": "맑음, -13~-6℃ · 한파주의보 발효 · 강수확률 0%",
        "dust": {
            "level": "좋음",
            "pm10": 16,
            "pm25": 7,
            "measuredAt": "06시 강동구 측정소",
            "outlook": "PM10 16·PM2.5 7㎍/㎥ — 1시간·24시간 모두 '좋음'. 국립환경과학원 05시 예보는 오늘(12-26)·내일(12-27) 서울 PM10·PM2.5 모두 '좋음'(청정 북서 기류 유입·원활한 대기 확산). 서울시 대기오염 주의보·경보는 발령 없음.",
        },
        "advice": "현재(06:22) -13℃·체감 -18~-19℃, 낮 최고 -6℃, 강수확률 0%입니다. 서울 전 지역에 12-25 21:00 한파주의보가 발효 중이고 순간풍속 55km/h 안팎의 강풍으로 체감온도가 더 낮습니다. 오늘 대기질은 '좋음'이지만 추위로 야외 걷기는 비추천하고 실내 관람 코스를 권합니다. 내일(12-27)은 -12~-2℃에 오후부터 눈이 예상됩니다.",
    }
    h["course"] = {
        "name": "한성백제박물관 실내 관람 코스",
        "subtitle": "집 → 9호선 중앙보훈병원역 3번 출입구 → 한성백제역 2번 출구 → 한성백제박물관 → (연계) 기획전시실 《다시, 한성》",
        "steps": 8000,
        "distance": "약 4,700~6,200보(추정) · 확정 도보(집↔중앙보훈병원역 0.57km + 한성백제역↔박물관 0.42km) 왕복 약 2.0km(약 2,700보) + 상설전시실(2,780㎡)·기획전시실 2시간 관람 동선 1.5~2.5km(약 2,000~3,500보, 시속 1.5~2.0km 가정)",
        "open": "12월 26일 토요일 09:00~18:00 정상 개관 · 상설전시실 무료 · 매주 월요일·1월 1일 휴관 · 입장 마감 시각·특별전 별도 요금은 공식 페이지에 표기 없음(미확인) · 야외 별관 백제집자리전시관은 2027년 7월까지 휴관",
        "access": "집→중앙보훈병원역 3번 출입구 도보 9분(568m) → 9호선 개화 방면 3정거장 7분 → 한성백제역 2번 출구 → 도보 7분(417m) → 총 25분, 편도 5.2km(Google Maps) · 대안 둔촌동역 3413번 버스 19분·2.7km · 도보 전체 3.8km·60분(한파 시 비추천) · 운임 미확인",
        "highlights": [
            "한성백제박물관 공식 관람안내에서 12월 26일(토) 09:00~18:00 정상 개관을 확인했습니다. 서울 송파구 위례성대로 71, 상설전시실 무료, 매주 월요일·1월 1일 휴관입니다.",
            "2012년 개관 후 첫 전면 개편(17개월 공사)을 마치고 12-22 16시 상설전시실이 재개관했습니다. 지상 1층 통합 전시실 약 2,780㎡, 관람 예상 1~2시간입니다.",
            "현재 전시: [선사고대기획전] 《다시, 한성 Hanseong, Once Again》(12-22~2027-02-21, 나주 정촌고분 금동신발·익산 입점리 고분 금동관모 등), 《삼국사기·삼국유사 – 백제를 기록하다》(11-27~2027-02-21, 옥산서원본 『삼국사기』 전권·『삼국유사』 파른본·육당문고본).",
            "1층 로비의 높이 10.8m 풍납토성 흙단면 전사벽과 유리 엘리베이터·관람 데크도 볼거리입니다. 단체 전시해설은 상설전 개편으로 잠시 중단 중입니다.",
            "확정 도보 구간 왕복 약 2.0km(약 2,700보)에 실내 관람 동선 1.5~2.5km(약 2,000~3,500보)를 더해 약 4,700~6,200보로 추정합니다(보폭 0.78m 가정, 공식 수치 아님). 8,000보에는 다소 못 미칠 수 있습니다.",
            "체감 -18~-19℃·강풍이라 바깥 보충 걷기는 비추천합니다. 8,000보를 채우려면 귀가 때 한성백제역에서 둔촌동역 방면으로 조금 더 걷거나 집 근처 실내 걷기로 보충하세요.",
        ],
        "mapUrl": "https://maps.google.com/?cid=1999239724116419886",
        "badge": "오늘 추천 · 한파 실내",
    }
    h["indoor"] = {
        "name": "기획전시실 《다시, 한성》·《삼국사기·삼국유사 – 백제를 기록하다》(코스 중 휴식)",
        "hours": "박물관 09:00~18:00 · 상설전시실 무료 · 매주 월요일 휴관",
        "access": "코스와 같은 박물관 내부(지하 1층 기획전시실 1·2, 상설전시실 2존 내 기획전시실)",
        "reason": "오늘 코스가 이미 실내 중심이라 12-22 재개관한 상설전시실과 함께 12-22 개막한 《다시, 한성》, 11-27 개막한 《삼국사기·삼국유사 – 백제를 기록하다》(둘 다 ~2027-02-21)를 휴식 지점으로 곁들였습니다.",
        "badge": "실내 휴식",
        "advice": "한파주의보·체감 -18~-19℃로 야외 체류는 최소화하고 박물관 실내 동선만 도세요. 왕복 약 4,700~6,200보 추정이라 8,000보에는 다소 못 미칠 수 있으니 귀가 때 계단·도보 이동을 조금 늘리거나 집 근처 실내 걷기로 보충하세요. 야외 별관 백제집자리전시관은 2027년 7월까지 휴관입니다.",
    }
    h["wrist"]["note"] = (
        "오늘 22:30 알림이 예정돼 있습니다. 한성백제박물관 실내 관람 코스는 약 4,700~6,200보 추정이라 "
        "8,000보에 다소 못 미칠 수 있으니, 자정 전에 손목닥터9988에서 100p를 받아 두세요. 자정이 지나면 사라집니다."
    )
    h["note"] = (
        "날씨·대기질은 2026-12-26 06:22~06:32 아침 브리핑 조회 기준입니다. 날씨 Apple Weather, 대기질 AirKorea 06시 "
        "관측·강동구 측정소, 예보는 국립환경과학원 확인. 한성백제박물관 관람 시간·입장료·전시 구성은 공식 홈페이지·"
        "재개관 공지, 접근 경로·이동 시간은 Google Maps로 확인했고, 실내 도보 거리·걸음수는 가정에 따른 추정치입니다."
    )

    # ---------- schedule ----------
    sch = data["schedule"]
    sch["date"] = "2026-12-26"
    items = {i["action"]: i for i in sch["items"]}
    b = items["☀️ 아침 브리핑"]
    b["detail"] = "날씨·대기질·오늘 일정·8천보 코스(한성백제박물관 실내) 브리핑"
    b["today"] = "done"
    b["todayLabel"] = "오늘 완료"
    b["tone"] = "green"
    b["lastRun"] = "2026-12-26 06:30"

    t = items["🪙 티스토리 암호화폐 블로그 자동 운영"]
    t["detail"] = "발행 직전 DKAPTCHA 지도 캡차로 미발행(3일 연속) — 원고·제목·태그 입력·자동저장 완료"
    t["today"] = "blocked"
    t["todayLabel"] = "캡차 대기"
    t["tone"] = "amber"
    t["lastRun"] = "2026-12-26 07:40"

    d = items["🖥️ 비서실 대시보드 일일 갱신"]
    d["detail"] = "사이트 5곳·블로그·어린이집·날씨 최신화 후 GitHub Pages 배포"
    d["today"] = "done"
    d["todayLabel"] = "오늘 완료"
    d["tone"] = "green"
    d["lastRun"] = "2026-12-26 07:58"

    k = items["🏫 명일로 어린이집 대기 현황 점검"]
    k["today"] = "upcoming"
    k["todayLabel"] = "11:30 예정"
    k["tone"] = "cyan"
    k["lastRun"] = "2026-12-25 11:38"

    n = items["🛍️ 네이버 주문 점검"]
    n["detail"] = "네이버 로그인 차단으로 12-04부터 조회 못 함(23일째) · 12-23 영수증 확인은 통과"
    n["today"] = "blocked"
    n["todayLabel"] = "조회 차단"
    n["tone"] = "amber"
    n["lastRun"] = "2026-12-25 19:06"

    w = items["🏃 손목닥터9988 포인트 적립 알림"]
    w["today"] = "upcoming"
    w["todayLabel"] = "22:30 예정"
    w["tone"] = "cyan"
    w["lastRun"] = "2026-12-25 22:36"

    # ---------- tasks ----------
    tasks = {t["id"]: t for t in data["tasks"]}
    tasks["adsense-review"]["title"] = "AdSense 재심사 미승인 — 보강·재신청 결정 대기"
    tasks["adsense-review"]["status"] = "결정 대기"
    tasks["adsense-review"]["tone"] = "amber"
    tasks["adsense-review"]["detail"] = (
        "12-13 09:28 고정 페이지·공지 보강 후 재심사 요청 → 12-22 17:59 KST 'Needs attention · Low value content'로 "
        "다시 미승인 판정(요청 후 13일 경과, Ads.txt Not applicable). 12-26 07:28·07:50 확인도 변동 없음. 추가 보강 후 재신청할지 성학 님 결정이 필요합니다."
    )
    tasks["tistory-publish-captcha"] = {
        "id": "tistory-publish-captcha",
        "title": "티스토리 12-26 글 발행 직전 DKAPTCHA 캡차 (3일 연속)",
        "tone": "amber",
        "tab": "blog",
        "due": "2026-12-26",
        "status": "대기",
        "detail": (
            "12-26 07:00 정기 실행은 카카오 간편로그인(캡차 없음)·제목·본문·카테고리·태그 입력·자동저장(07:25:59)까지 "
            "마쳤으나 '공개 발행' 클릭(07:25:59) 직후 DKAPTCHA 지도 캡차('___효주택' — 지도에 '한효주택')가 떠 미발행으로 끝났습니다"
            "(원고 work/2026-12-26/ 보존). 12-24·12-25에 이어 3일 연속이며, 07:35 세션이 닫혀 지금은 열린 캡차 화면이 없습니다."
        ),
    }
    tasks["naver-security"]["title"] = "네이버 로그인 차단 — QR 코드 로그인 대기"
    tasks["naver-security"]["detail"] = (
        "12-04부터 23일째 19:00 주문·리뷰 점검이 멈춰 있습니다(12-25 19:06 점검도 조회 못 함). "
        "12-23 23:26 영수증 보안 확인(해삼)은 통과했으나 네이버가 '이 환경에서는 로그인할 수 없어요'로 막았고, "
        "일회용 번호 두 차례가 거절된 뒤 QR 코드 로그인에서 스캔 전 앱이 닫혔습니다. "
        "시간 되실 때 QR 코드를 새로 띄워 드리면 로그인 후 밀린 내역을 바로 확인합니다."
    )
    tasks["ga4-sc"]["detail"] = (
        "GA4 보고서는 12-26에도 정상 로딩됐지만, Search Console 연결 권장 카드는 "
        "EZInvestDaily·maum-tarot 두 속성에 계속 미연결로 떠 있습니다."
    )
    tasks["amirer-sc"]["detail"] = (
        "속성은 Search Console 목록에 있지만 12-26 조회에서도 '접근 권한 없음'이라 검색 성과가 잡히지 않습니다(HTML 파일 인증 방식)."
    )
    tasks["sajulens-ga4"]["detail"] = (
        "12-18 23:22 saju-web PR #4 머지로 sajulens.kr 페이지에 GA4 측정 태그가 붙었지만, "
        "12-26 확인에서도 이 Google 계정의 GA4 계정·속성 어디에도 사주렌즈 웹 속성·스트림이 보이지 않아 수치가 잡히지 않습니다. "
        "측정 ID가 어느 계정 속성인지 확인이 필요합니다."
    )
    tasks["pickmind-ads"]["detail"] = (
        "pickmind.kr·onulmaumtarot.kr·sajulens.kr·babyready.kr 4곳이 'Needs attention · Low value content'"
        "(Ads.txt Not found), tokenpilot.tistory.com도 12-22 17:59 재심사 미승인으로 'Needs attention · Low value content'고, "
        "naejipmaryeon.tistory.com만 'Getting ready'입니다."
    )
    data["tasks"] = [tasks[k] for k in [
        "adsense-review", "tistory-publish-captcha", "naver-security", "child-register", "review-mega",
        "ga4-sc", "amirer-sc", "sajulens-ga4", "pickmind-ads",
    ]]

    # ---------- links ----------
    for link in data["links"]:
        if link["label"] == "전쟁기념관 산책":
            link["icon"] = "🏛️"
            link["label"] = "한성백제박물관 산책"
            link["sub"] = "오늘 걷기 코스 · 지도"
            link["url"] = "https://maps.google.com/?cid=1999239724116419886"

    # ---------- footer ----------
    data["footer"]["nextUpdates"] = [
        {"time": "오늘 11:30", "label": "어린이집 대기 현황 점검"},
        {"time": "오늘 19:00", "label": "네이버 주문·리뷰 점검(로그인 차단)"},
        {"time": "오늘 22:30", "label": "손목닥터9988 포인트 알림"},
        {"time": "내일 06:23", "label": "아침 브리핑"},
        {"time": "내일 07:00", "label": "티스토리 블로그 자동 발행"},
    ]

    SRC.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("dashboard.json 갱신 완료 (2026-12-26)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
