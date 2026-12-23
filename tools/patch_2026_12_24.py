#!/usr/bin/env python3
"""2026-12-24(목) 비서실 대시보드 일일 갱신 패치.

dashboard.json 을 읽어 오늘 확인한 값으로 갱신합니다.
실행: python3 tools/patch_2026_12_24.py && python3 tools/sync_fallback.py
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
    meta["updatedAt"] = "2026-12-24T07:48:00+09:00"
    meta["updatedDateLabel"] = "2026년 12월 24일 (목)"
    meta["updatedTimeLabel"] = "07:48"
    meta["sourceNote"] = (
        "2026-12-24 07:36~07:49 직접 점검 — 티스토리 78건(오늘 정기 발행은 발행 직전 캡차로 미발행) · "
        "운영 사이트 5곳(사주 오늘 자 05:38 반영) · Search Console·AdSense·GA4 조회 · "
        "어린이집 11곳(12-23 수치) · 흐림 -1~5℃ · 서울공예박물관 실내 코스"
    )

    # ---------- kpis ----------
    kpis = {k["id"]: k for k in data["kpis"]}
    kpis["blog"]["value"] = "78"
    kpis["blog"]["sub"] = "색인 93건 · 노출 406회 · 방문 463명(12-24 확인)"
    kpis["sites"]["sub"] = "5곳 모두 200 정상 · 사주 운세 오늘 자 05:38 반영"
    kpis["daycare"]["sub"] = "명일로 9곳 · 진황도로 2곳 · 대기 620명"
    kpis["naver"]["sub"] = "12-03 확인 기준 · 조회 21일 차단"
    kpis["schedule"]["sub"] = "06:30 브리핑 · 07:25 티스토리 캡차 대기 · 22:30 손목닥터"

    # ---------- blog ----------
    blog = data["blog"]
    blog["totalPosts"] = 78
    blog["latest"] = {
        "date": "2026-12-23T08:18:58+09:00",
        "dateLabel": "2026.12.23 08:18",
        "title": "엔비디아 주가 4.6% 하락 이유: S&P 신용등급 AA- 강등과 미국 반도체 수출통제법(S. 6088) 통과, 트럼프 거부권 변수 정리",
        "url": "https://tokenpilot.tistory.com/80",
        "category": "미국 주식",
        "series": "별도 경로",
        "verified": "RSS 제목·발행 시각(08:18:58)·sitemap(/80) 확인",
    }

    stats = {s["label"]: s for s in blog["stats"]}
    stats["누적 발행"]["value"] = "78"
    stats["누적 발행"]["hint"] = "2026-12-24 07:25 기준 · 12-23 08:18 별도 경로(/80) 포함 · 12-24 정기 실행은 발행 직전 캡차로 미발행"
    stats["누적 발행"]["trend"] = "up"
    stats["색인된 페이지"]["value"] = "93"
    stats["색인된 페이지"]["hint"] = "미색인 16건 · 12-18 갱신 보고서(12-24 확인)"
    stats["검색 노출"]["value"] = "406"
    stats["검색 노출"]["hint"] = "최근 3개월(11/16~12/21) · 클릭 4 · CTR 1%"
    stats["검색 노출"]["trend"] = "up"
    stats["평균 순위"]["value"] = "12.6"
    stats["평균 순위"]["hint"] = "최근 3개월 (12-23 12.6 → 12.6)"
    stats["평균 순위"]["trend"] = "up"
    stats["GA4 활성 사용자"]["value"] = "463"
    stats["GA4 활성 사용자"]["hint"] = "최근 28일 · 07:14 조회(7일 257명·조회 278회)"
    stats["GA4 활성 사용자"]["trend"] = "up"

    blog["indexing"]["indexed"] = 93
    blog["indexing"]["notIndexed"] = 16
    blog["indexing"]["reportUpdated"] = "2026-12-18"
    blog["indexing"]["previous"] = {"indexed": 84, "notIndexed": 14, "label": "12-14 보고서"}
    blog["indexing"]["reasons"] = [
        {"label": "대체 페이지(정규 태그)", "count": 5},
        {"label": "발견됨 - 색인 안 됨", "count": 5},
        {"label": "크롤링됨 - 색인 안 됨", "count": 2},
        {"label": "robots.txt 차단", "count": 3},
        {"label": "기타 4xx", "count": 1},
    ]
    blog["indexing"]["note"] = (
        "12-18 갱신 보고서에서 색인 93건·미색인 16건으로 늘었습니다(12-14 보고서 84·14). "
        "미색인 사유는 대체 페이지(정규 태그) 5·발견됨-색인 안 됨 5·크롤링됨-색인 안 됨 2·"
        "robots.txt 차단 3·기타 4xx 1이고, 12-24 07:15 조회에서도 같은 값이었습니다."
    )

    sc = blog["searchConsole"]
    sc["period"] = "최근 3개월 (2026-11-16 ~ 12-21 데이터)"
    sc["clicks"] = 4
    sc["impressions"] = 406
    sc["ctr"] = "1%"
    sc["avgPosition"] = 12.6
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
        "12-24 07:15 조회: 최근 3개월 노출 406·클릭 4·CTR 1%·평균 12.6위 — 12-23(397·4·1%·12.6)보다 "
        "노출 9건 늘고 평균 순위는 그대로입니다. 데이터 구간이 12/21까지로 하루 늘었고 클릭은 4건 "
        "그대로입니다. 상위 검색어는 23행이고 업비트 상장빔이 4→5로 늘었습니다."
    )

    ga = blog["ga4"]
    ga["property"] = "EZInvestDaily · 12-24 조회"
    ga["last28"] = {"activeUsers": 463, "views": 622, "sessions": None, "organic": None, "direct": None}
    ga["last7"] = {"activeUsers": 257, "views": 278, "sessions": None, "organic": None, "direct": None}
    ga["note"] = (
        "12-24 07:14~07:17 GA4 정상 로딩. 최근 28일 활성 463명(+844.9%)·이벤트 2.2K(+371.8%)·조회 622회"
        "(+291.2%)(12-23 430·2.1K·592 → 활성 +33·조회 +30), 최근 7일 활성 257명(+117.8%)·이벤트 1.1K"
        "(+91.9%)·조회 278회(+84.1%)(12-23 249·1K·266). 7일 국가 한국 51·미국 48·독일 30·인도 23·"
        "네덜란드 19·폴란드 18·일본 16, 도시 서울 24·프랑크푸르트 23·바르샤바 17·스기나미 16·"
        "부쿠레슈티 7·애스펀 7·고양 1. 세션 채널 Direct 235·Organic Search 29·Referral 3·Organic Social 1·"
        "Unassigned 1, 소스 (direct)/(none) 235·daum/organic 28·suimsoft-lab.github.io/referral 3·"
        "t.co/referral 1·google/organic 1·bing/organic 0. 7일 조회 상위: EZInvestDaily 8, 블로그 소개 8, "
        "편집 원칙 7, 네이버·두나무 합병 1, FOMC 글 1. GA4–Search Console 속성 연결은 계속 미연결입니다."
    )
    ga["stale"] = False
    ga["checkedAt"] = "2026-12-24 07:14"
    ga["status"] = "정상"

    ads = blog["adsense"]
    ads["status"] = "Needs attention · Low value content"
    ads["result"] = "12-22 17:59 KST 재심사 다시 미승인 — 추가 보강·재신청 여부 성학 님 결정 대기"
    ads["days"] = 11
    ads["since"] = "2026-12-13"
    ads["adsTxt"] = "Not applicable"
    ads["updated"] = "2026-12-22 17:59"
    ads["note"] = (
        "12-13 09:28 성학 님 지시로 고정 페이지·공지를 보강하고 재심사를 요청해 'Getting ready'로 돌아갔으나, "
        "12-22 17:59 KST에 'Needs attention · Low value content'로 다시 미승인 판정됐습니다(요청 후 11일 경과, "
        "이전 신청은 25일 소요). 12-24 07:16 재확인에서도 상태·Ads.txt(Not applicable)·마지막 업데이트"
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
        {
            "date": "2026.12.19",
            "title": "앤트로픽 나스닥100 편입일 12월 21일: 주가 12.78% 급등과 지수 추종 매수 수요, 보호예수 변수 정리",
            "url": "https://tokenpilot.tistory.com/74",
            "category": "미국 주식",
            "source": "12-19 08:20 별도 작업",
        },
        {
            "date": "2026.12.19",
            "title": "일본은행 금리 인상 1.50% 31년 만에 최고…엔화 160엔대, 비트코인·이더리움은 왜 올랐나",
            "url": "https://tokenpilot.tistory.com/73",
            "category": "코인 뉴스",
            "source": "정기 실행",
        },
    ]

    blog["notices"] = [
        "Search Console·AdSense는 2026-12-24 07:14~07:49에 Google 계정으로 직접 확인했습니다. 티스토리 노출·클릭·평균 순위는 최근 3개월(11/16~12/21) 값이고, 색인 수치는 12/18 갱신 보고서(93/16) 기준입니다. 사이트 3곳의 노출·클릭은 최근 3개월(9/22~12/21) 값입니다.",
        "AdSense: tokenpilot.tistory.com은 12-13 09:28 재심사 요청 후 12-22 17:59 KST에 'Needs attention · Low value content'로 다시 미승인 판정됐습니다(요청 후 11일 경과, Ads.txt Not applicable). 추가 보강·재신청 여부는 성학 님 결정이 필요합니다. 같은 계정 사이트 6곳 중 승인(Ready)된 곳은 아직 없고 naejipmaryeon.tistory.com만 'Getting ready'입니다.",
        "GA4: 12-24 07:14~07:49 조회 — 정상 로딩. 최근 28일 활성 463명·조회 622회(7일 257명·278회)로 12-23(430·592 / 249·266)보다 늘었고, onulmaumtarot.kr는 28일 활성 401명·조회 883회(7일 11명·17회)로 12-23(411·931 / 37·52)에서 7일 값이 크게 줄었습니다. sajulens.kr은 12-18 PR #4로 사이트에 GA4 태그가 추가됐지만 이 계정의 GA4 계정 4개·속성 어디에도 사주렌즈 웹 속성·스트림이 없어 수치가 잡히지 않습니다. pickmind.kr·amirer21.github.io·eu-spoon.vercel.app은 이 계정에 GA4 속성이 없습니다.",
        "Search Console은 onulmaumtarot.kr·sajulens.kr·pickmind.kr 3곳만 소유권이 확인돼 있고(3개월 클릭 183·노출 4,016·평균 11.3 / 19·169·20.9 / 39·105·22.8), amirer21.github.io는 속성 목록에는 있으나 12-24 조회에서도 '접근 권한 없음'이었습니다. eu-spoon.vercel.app은 속성 목록에 없습니다.",
        "누적 78건은 12-23 08:18:58 별도 경로(/80, 미국 주식)가 더해진 수입니다(게시글 78개, sitemap 최대 /80). 12-24 07:00 정기 실행은 로그인·원고 입력·자동저장까지 마쳤으나 공개 발행 직전 DKAPTCHA 지도 캡차로 미발행됐습니다(원고 work/2026-12-24/ 보존).",
        "sajulens.kr/fortune/daily/는 12-24 07:38 조회에서 '2026년 12월 24일 (목) 임신(壬申)일' 자가 정상 반영돼 있었습니다. Daily fortune rebuild 정기 실행(run 51432688412)이 05:37:44~05:38:42 KST에 성공했습니다(예정 00:15보다 약 5시간 22분 지연). 지시대로 수동 재빌드는 하지 않았습니다. saju-web #5·maum-tarot #4(셀프 환불) PR은 계속 draft 미머지입니다.",
    ]

    # ---------- websites ----------
    websites = blog["websites"]
    websites["checkedAt"] = "2026-12-24 07:37"
    websites["summary"] = {"total": 5, "online": 5, "avgMs": 415}
    websites["note"] = (
        "접속 상태·응답 속도는 2026-12-24 07:37 KST에 직접 조회한 값이고(리다이렉트 포함·1회 측정), "
        "Google 검색(Search Console)·애드센스·GA4도 같은 날 07:14~07:49에 Google 계정으로 직접 확인했습니다. "
        "노출·클릭·평균 순위는 최근 3개월(티스토리는 11/16~12/21 데이터, 사이트는 9/22~12/21) 값이고, "
        "색인 수치는 12/18 갱신 보고서 기준입니다. "
        "5곳 모두 HTTP 200으로 응답했고 sajulens.kr의 오늘의 운세는 05:37:44~05:38:42 정기 재빌드 성공으로 "
        "12-24(목) 임신(壬申)일 자로 반영됐습니다(예정 00:15보다 약 5시간 22분 늦음). "
        "amirer21.github.io에는 12-23 08:27 PR #197(Solar Decide 베타 동의 조건·403 오류 가이드)이 "
        "병합·배포됐고, eu-spoon 마지막 푸시는 12-21 00:16, onulmaumtarot.kr 12-22 13:59, sajulens.kr "
        "12-22 11:28, pickmind.kr 12-22 13:58 그대로입니다. "
        "onulmaumtarot.kr 183클릭·4,016노출(180·3,977에서 증가)·4.6%·11.3위, "
        "sajulens.kr 19·169·11.2%·20.9위, pickmind.kr 39·105·37.1%·22.8위입니다. "
        "saju-web #5·maum-tarot #4 PR은 계속 draft 미머지입니다."
    )

    sites = {s["id"]: s for s in websites["sites"]}

    am = sites["amirer21"]
    am["status"] = 200
    am["ms"] = 217
    am["content"] = {
        "label": "최신 글",
        "title": "Solar Decide 403 오류 점검: 12월 23일 베타 동의 조건과 판단 API 활용법",
        "meta": "2026-12-23 08:27 푸시 · Pages 배포 성공",
        "url": "https://amirer21.github.io/ko/2026/ai/solar-decide-beta-consent-403-guide/",
    }
    am["github"] = {
        "push": "2026-12-23 08:27",
        "commit": "docs: add Solar Decide beta consent and 403 troubleshooting guide (#197)",
        "ci": "Pages 배포 성공",
        "ciTone": "green",
        "ciAt": "2026-12-23 08:29",
    }
    am["searchConsole"] = {
        "registered": False,
        "status": "미등록",
        "note": "속성은 목록에 있으나 12-24 조회에서도 접근 권한 없음(소유권 미인증)",
    }
    am["analytics"]["note"] = "이 사이트용 GA4 속성 없음(별도 계정 amirer21_github.io에는 '오늘의 마음 타로' 속성만 있음)"

    eu = sites["euspoon"]
    eu["status"] = 200
    eu["ms"] = 102
    eu["content"]["meta"] = "2026-12-24 07:37 확인 · 마지막 푸시 12-21 00:16"
    eu["github"] = {
        "push": "2026-12-21 00:16",
        "commit": "feat: manage and persist ingredient records",
        "ci": "Vercel 자동 배포",
        "ciTone": "slate",
        "ciAt": None,
    }

    ta = sites["tarot"]
    ta["status"] = 200
    ta["ms"] = 730
    ta["content"] = {
        "label": "콘텐츠",
        "title": "무료 연애 타로·오늘의 타로 메인 화면과 2027 신년 타로 상단 노출",
        "meta": "2026-12-24 07:37 확인 · 마지막 푸시 12-22 13:59(PR #6 심야 판독기 팝업 제거)",
        "url": "https://www.onulmaumtarot.kr/",
    }
    ta["github"] = {
        "push": "2026-12-22 13:59",
        "commit": "PR #6 홈의 심야 판독기 안내 팝업 제거 (+PR #5 2027 신년 타로 홈 상단)",
        "ci": "Vercel 자동 배포",
        "ciTone": "slate",
        "ciAt": None,
    }
    ta["searchConsole"] = {
        "registered": True,
        "property": "onulmaumtarot.kr",
        "period": "2026-09-22~12-21",
        "clicks": 183,
        "impressions": 4016,
        "ctr": "4.6%",
        "avgPosition": 11.3,
        "indexed": 133,
        "notIndexed": 94,
        "indexUpdated": "2026-12-18",
    }
    ta["analytics"] = {
        "status": "ok",
        "property": "maum-tarot",
        "activeUsers28d": 401,
        "activeUsers7d": 11,
        "views28d": 883,
        "views7d": 17,
        "views28dShort": False,
        "note": (
            "12-24 07:44~07:49 조회 — 28일 활성 401명(+47.4%)·조회 883회(-37.6%)·이벤트 3.4K(-14.4%), "
            "7일 활성 11명(-92.9%)·조회 17회(-95.7%)·이벤트 72(-94.5%)(12-23 37·52·193에서 큰 폭 감소). "
            "7일 세션 채널은 Direct 7·Organic Search 5·AI Assistant 0·Organic Social 0, 소스 "
            "(direct)/(none) 7·google/organic 3·m.search.naver.com/referral 1·naver/organic 1, "
            "7일 국가 한국 6·중국 3·미국 1입니다. 7일 조회 상위는 무료 연애 타로·오늘의 타로 5, "
            "상대방 속마음 3카드 2, 무료 Yes No 타로 2입니다."
        ),
        "asOf": "2026-12-24 07:49 조회",
    }

    sa = sites["sajulens"]
    sa["status"] = 200
    sa["ms"] = 352
    sa["content"] = {
        "label": "운세",
        "title": "띠별 오늘의 운세 2026년 12월 24일 (목) 정상 반영 — 임신(壬申)일",
        "meta": "07:38 확인 · Daily fortune rebuild 05:37:44~05:38:42 성공(예정 00:15보다 약 5시간 22분 지연)",
        "url": "https://sajulens.kr/fortune/daily/",
    }
    sa["github"] = {
        "push": "2026-12-22 11:28",
        "commit": "PR #6 2027 신년운세 전용 랜딩·홈 상단 배너 머지",
        "ci": "12-24 05:38 정기 실행 성공 · 오늘 자 반영",
        "ciTone": "green",
        "ciAt": "2026-12-24 05:38",
    }
    sa["searchConsole"] = {
        "registered": True,
        "property": "sajulens.kr",
        "period": "2026-09-22~12-21",
        "clicks": 19,
        "impressions": 169,
        "ctr": "11.2%",
        "avgPosition": 20.9,
        "indexed": 27,
        "notIndexed": 33,
        "indexUpdated": "2026-12-18",
    }
    sa["analytics"] = {
        "status": "미연결",
        "note": "12-18 23:22 PR #4로 GA4 측정 태그가 사이트에 붙었지만(12-24 확인), 이 계정의 GA4 계정 4개·속성 어디에도 사주렌즈 웹 속성·스트림이 없어 수치가 잡히지 않습니다.",
    }

    pi = sites["pickmind"]
    pi["status"] = 200
    pi["ms"] = 676
    pi["content"] = {
        "label": "콘텐츠",
        "title": "'PickMind 심리 테스트' 메인과 결산·연애 테스트 노출",
        "meta": "2026-12-24 07:37 확인 · 마지막 푸시 12-22 13:58(PR #3 머지)",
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
        "period": "2026-09-22~12-21",
        "clicks": 39,
        "impressions": 105,
        "ctr": "37.1%",
        "avgPosition": 22.8,
        "indexed": 6,
        "notIndexed": 2,
        "indexUpdated": "2026-12-18",
    }

    # ---------- daycare ----------
    dc = data["daycare"]
    dc["checkedAt"] = "2026-12-23 11:37"
    dc["comparedTo"] = "2026-12-22"
    dc["summary"]["waitingTotal"] = 620
    dc["summary"]["note"] = (
        "0세반 정원에 여유가 있는 곳 6곳: 행복한(5자리, 단 전체 16/16 만실), 길동새순(3), "
        "구립둔촌·이루니키즈(각 2), 엔젤·구립둔촌푸르지오(각 1). 11곳 대기 합계는 620명(전일 619 → ▲1)."
    )
    waiting = {
        "엔젤어린이집": (32, -1),
        "구립둔촌어린이집": (204, -1),
        "사랑어린이집": (82, 0),
        "행복한어린이집": (15, 1),
        "예맘어린이집": (37, 0),
        "구립둔촌푸르지오어린이집": (87, 0),
        "길동새순어린이집": (18, 0),
        "구립길동어린이집": (64, 2),
        "이루니키즈어린이집": (80, 0),
        "아기랑놀이랑어린이집": (0, 0),
        "이큐어린이집": (1, 0),
    }
    for c in dc["centers"]:
        w, ch = waiting[c["name"]]
        c["total"]["waiting"] = w
        c["total"]["change"] = ch
    dc["note"] = (
        "12-23 11:37 점검(수요일)이 마지막 확인분입니다(오늘 12-24 11:30 회차는 실행 전). "
        "아이사랑 입소대기 신청 페이지의 지역 선택 위젯이 정상 작동해 서울특별시>강동구>명일로·진황도로로 직접 조회했고, "
        "정원·현원·대기·신학기 모집 인원을 모두 12-23 값으로 확인했습니다. "
        "11곳 모두 현원 변동이 없어 정보공시 0세반 재확인은 생략했고(엔젤 6/5·구립둔촌 6/4·사랑 9/9 만실·행복한 15/10·"
        "예맘 12/12 만실·둔촌푸르지오 6/5·길동새순 9/6·구립길동 6/6 만실·이루니키즈 6/4), "
        "대기 변동은 구립길동 62→64(▲2)·행복한 14→15(▲1)·엔젤 33→32(▼1)·구립둔촌 205→204(▼1)로 합계 619→620(▲1)이며 "
        "나머지 7곳은 변동 없습니다. 신학기 모집 인원은 11곳 모두 변동 없습니다. "
        "행복한어린이집은 전체 16/16 만실 유지(0세반 15/10)입니다. 대기 인원은 전체 연령 합산입니다."
    )

    # ---------- naver ----------
    nv = data["naver"]
    nv["lastChecked"] = "2026-12-03 19:01"
    nv["nextCheck"] = "오늘 19:00 회차 — 네이버 로그인이 막혀 있으면 다시 조회하지 못합니다"
    nv["blocked"]["days"] = 21
    nv["blocked"]["message"] = (
        "네이버 로그인 세션이 풀린 뒤 12-04부터 21일째 주문·리뷰 조회를 못 하고 있습니다. "
        "12-23 23:26 성학 님께서 영수증 보안 확인(해삼)을 마치셨지만 네이버가 '이 환경에서는 로그인할 수 없어요'로 "
        "로그인을 막았고, 일회용 번호 두 차례(23:28·23:30)가 거절된 뒤 QR 코드 로그인 화면에서 스캔 전 앱이 닫혀 "
        "멈춘 상태입니다. 시간 되실 때 말씀해 주시면 QR 코드를 새로 띄워 드리고, 로그인되면 밀린 내역을 바로 확인합니다."
    )
    nv["note"] = (
        "포인트 기준: 구매 3,000원 이상은 텍스트 리뷰 50원, 사진·동영상 리뷰 150원. 3,000원 미만 주문은 적립 안내가 없습니다. "
        "12-23 19:05 점검도 조회하지 못했고, 밤 23:26 영수증 보안 확인은 통과했으나 네이버 환경 차단과 "
        "일회용 번호 거절로 로그인은 되지 않았습니다(마지막 성공 확인 12-03 19:01)."
    )

    # ---------- health ----------
    h = data["health"]
    h["date"] = "2026-12-24"
    h["dateLabel"] = "2026년 12월 24일 (목)"
    h["weather"] = {
        "place": "서울 강동구",
        "low": "-1℃",
        "high": "5℃",
        "apparent": "0℃ (체감 0℃, 06:20)",
        "precip": "강수확률 0%",
        "sunrise": "07:43",
        "sunset": "17:18",
        "summary": "흐림, -1~5℃ · 강수확률 0% · 특보 없음",
        "dust": {
            "level": "나쁨",
            "pm10": 57,
            "pm25": 46,
            "measuredAt": "06시 강동구 측정소",
            "outlook": "PM10 57·PM2.5 46㎍/㎥ — PM10은 '보통', PM2.5는 '나쁨'(1시간·24시간 모두). 국립환경과학원 05시 예보는 오늘(12-24) 서울 PM2.5 '나쁨'·PM10 '보통'(수도권·충청권·대구 '나쁨'), 내일(12-25) 서울 PM2.5·PM10 모두 '보통'(수도권은 새벽까지 '나쁨' 후 청정 기류) 예상. 서울시 대기오염 주의보·경보는 발령 없음.",
        },
        "advice": "현재(06:20) 0℃·체감 0℃, 낮 최고 5℃, 강수확률 0%입니다. 오늘 서울 PM2.5가 '나쁨' 예보이고 강동구 06시 관측도 '나쁨'(46㎍/㎥)이라 야외 대신 실내 걷기 코스로 정했습니다. 기상특보는 없습니다(기상청 06:20 확인). 내일 오후부터 찬 공기가 내려와 모레(12-26) 아침 서울 -13℃ 전망입니다.",
    }
    h["course"] = {
        "name": "서울공예박물관 실내 관람 코스",
        "subtitle": "집 → 5호선 둔촌동역 → 종로3가역(15정거장) → 3호선 안국역 1번 출구 도보 1분 → 서울공예박물관 전시1·2·3동·교육동 5층 전망대·공예별당 → (연계) 국립현대미술관 서울",
        "steps": 8000,
        "distance": "약 4.3~6.3km, 약 5,500~8,100보(추정) · 확정 도보(집↔둔촌동역 534m + 안국역↔박물관 116m)×2 약 1.3km(약 1,670보) + 5개 동 전시 7개 2~2.5시간 관람 동선 3.0~5.0km(약 3,800~6,400보, 시속 1.5~2.0km 가정)",
        "open": "12월 24일 목요일 10:00~18:00(입장 마감 17:30) 정상 개관 · 매주 월요일(공휴일이면 운영)·1월 1일 휴관 · 무료 입장(개인 자유관람, 예약 불필요) · 12-25 정상 운영, 다음 휴관 12-28(월)",
        "access": "집→둔촌동역 도보 9분(534m) → 5호선 방화역 방면 15정거장 31분 → 종로3가역 → 3호선 구파발역 방면 1정거장 2분 → 안국역 1번 출구 → 도보 2분(116m·공식 안내 1분 60m) → 총 54분, 18.4km · 대안 9호선 중앙보훈병원역 출발 약 70분 · 운임 미확인",
        "highlights": [
            "서울공예박물관(SeMoCA) 공식 홈페이지에서 12월 24일(목) 10:00~18:00(입장 마감 17:30)·매주 월요일 휴관·무료 입장을 확인했습니다. 서울 종로구 율곡로3길 4(안국동)에 있습니다.",
            "옛 풍문여고 5개 동을 리모델링한 국내 첫 공립 공예 전문 박물관으로, 전시1동(공예도서실·상설·기획), 전시2동(상설·공예아카이브실), 전시3동(상설·보이는 수장고), 교육동(어린이박물관·카페·5층 전망대), 안내동·공예별당으로 이어지는 실내 동선입니다.",
            "현재 전시: 상설 《장인, 세상을 이롭게 하다》(전시1동 2층)·《자수, 염원을 그리다》(전시3동 2층), 기획 《에퀴녹스: 추분_춘분》(전시1동 3층, 2026-09-22~2027-03-07), 《안동별궁, 시간의 겹》(전시3동 3층, 2026-04-28~2027-08-29), 《공예동행@쇼윈도 #7》(전시3동 1층, 2026-12-16~2027-01-31).",
            "연말 12-31 종료되는 《漆-옻나무에서 칠기로》가 전시2동 3층 공예아카이브실에서 열립니다(화~금 10:00~17:30, 11:30~13:00 휴실, 입장 마감 17:00). 목요일인 오늘 관람 가능합니다.",
            "확정 도보 구간(집↔둔촌동역 + 안국역↔박물관 왕복) 약 1.3km(약 1,670보)에 박물관 내부 관람 동선 3.0~5.0km(약 3,800~6,400보)를 더해 약 4.3~6.3km·약 5,500~8,100보로 추정합니다(보폭 0.78m 가정, 공식 수치 아님).",
            "8,000보를 확실히 채우려면 마당 건너 국립현대미술관 서울(도보 0.4km·7분, 목요일 10:00~18:00, 통합관람권 10,000원)을 이어 보세요. PM2.5 '나쁨'이라 북촌·인사동 야외 산책은 짧게만 권합니다.",
        ],
        "mapUrl": "https://maps.google.com/?cid=3229219579090202110",
        "badge": "오늘 추천 · 미세먼지 실내",
    }
    h["indoor"] = {
        "name": "서울공예박물관 전시2동 3층 공예아카이브실·교육동 5층 전망대(코스 중 휴식)",
        "hours": "박물관 10:00~18:00(입장 마감 17:30) · 아카이브실 화~금 10:00~17:30(11:30~13:00 휴실, 입장 마감 17:00) · 무료",
        "access": "코스와 같은 박물관 내부(전시2동 3층 공예아카이브실, 교육동 4층 카페·5층 전망대)",
        "reason": "오늘 코스가 이미 전 구간 실내라, 연말 12-31 종료되는 아카이브실 《漆-옻나무에서 칠기로》와 교육동 4층 카페·5층 전망대를 휴식 지점으로 곁들였습니다.",
        "badge": "실내 휴식",
        "advice": "기온이 -1~5℃이고 강수확률 0%지만 PM2.5 '나쁨'이라 실내 관람으로 8,000보를 채우는 편이 좋습니다. 8,000보를 확실히 채우려면 마당 건너 국립현대미술관 서울(도보 7분)을 이어 보세요. 북촌·인사동 야외 산책은 짧게만 권합니다.",
    }
    h["wrist"]["note"] = (
        "오늘 22:30 알림이 예정돼 있습니다. 서울공예박물관 실내 관람 코스 약 4.3~6.3km(5,500~8,100보 환산)로 "
        "8,000보에 닿을 수 있으니, 자정 전에 손목닥터9988에서 100p를 받아 두세요. 자정이 지나면 사라집니다."
    )
    h["note"] = (
        "날씨·대기질은 2026-12-24 06:20~06:24 아침 브리핑 조회 기준입니다. 날씨 Apple Weather, 대기질 AirKorea 06시 "
        "관측·강동구 측정소, 예보는 국립환경과학원 확인. 박물관 관람 시간·입장료·전시 구성은 공식 홈페이지, "
        "접근 경로·이동 시간은 Google Maps로 확인했고, 실내 도보 거리·걸음수는 가정에 따른 추정치입니다."
    )

    # ---------- schedule ----------
    sch = data["schedule"]
    sch["date"] = "2026-12-24"
    items = {i["action"]: i for i in sch["items"]}
    b = items["☀️ 아침 브리핑"]
    b["detail"] = "날씨·대기질·오늘 일정·8천보 코스(서울공예박물관 실내) 브리핑"
    b["today"] = "done"
    b["todayLabel"] = "오늘 완료"
    b["tone"] = "green"
    b["lastRun"] = "2026-12-24 06:30"

    t = items["🪙 티스토리 암호화폐 블로그 자동 운영"]
    t["detail"] = "발행 직전 DKAPTCHA 지도 캡차로 미발행 — 원고·제목·태그 입력·자동저장 완료"
    t["today"] = "blocked"
    t["todayLabel"] = "캡차 대기"
    t["tone"] = "amber"
    t["lastRun"] = "2026-12-24 07:25"

    d = items["🖥️ 비서실 대시보드 일일 갱신"]
    d["detail"] = "사이트 5곳·블로그·어린이집·날씨 최신화 후 GitHub Pages 배포"
    d["today"] = "done"
    d["todayLabel"] = "오늘 완료"
    d["tone"] = "green"
    d["lastRun"] = "2026-12-24 07:48"

    k = items["🏫 명일로 어린이집 대기 현황 점검"]
    k["today"] = "upcoming"
    k["todayLabel"] = "11:30 예정"
    k["tone"] = "cyan"
    k["lastRun"] = "2026-12-23 11:37"

    n = items["🛍️ 네이버 주문 점검"]
    n["detail"] = "네이버 로그인 차단으로 12-04부터 조회 못 함(21일째) · 12-23 영수증 확인은 통과"
    n["today"] = "blocked"
    n["todayLabel"] = "조회 차단"
    n["tone"] = "amber"
    n["lastRun"] = "2026-12-23 19:05"

    w = items["🏃 손목닥터9988 포인트 적립 알림"]
    w["today"] = "upcoming"
    w["todayLabel"] = "22:30 예정"
    w["tone"] = "cyan"
    w["lastRun"] = "2026-12-23 22:35"

    # ---------- tasks ----------
    tasks = {t["id"]: t for t in data["tasks"]}
    tasks["adsense-review"]["title"] = "AdSense 재심사 미승인 — 보강·재신청 결정 대기"
    tasks["adsense-review"]["status"] = "결정 대기"
    tasks["adsense-review"]["tone"] = "amber"
    tasks["adsense-review"]["detail"] = (
        "12-13 09:28 고정 페이지·공지 보강 후 재심사 요청 → 12-22 17:59 KST 'Needs attention · Low value content'로 "
        "다시 미승인 판정(요청 후 11일 경과, Ads.txt Not applicable). 12-24 07:16 확인도 변동 없음. 추가 보강 후 재신청할지 성학 님 결정이 필요합니다."
    )
    tasks["tistory-publish-captcha"] = {
        "id": "tistory-publish-captcha",
        "title": "티스토리 12-24 글 발행 직전 DKAPTCHA 캡차",
        "tone": "amber",
        "tab": "blog",
        "due": "2026-12-24",
        "status": "대기",
        "detail": (
            "12-24 07:00 정기 실행은 카카오 로그인(캡차 없음)·제목·본문·카테고리·태그 입력·자동저장(07:14:02)까지 "
            "마쳤으나 '공개 발행' 직후 DKAPTCHA 지도 캡차('삼성맨___')가 떠 미발행으로 끝났습니다(원고 work/2026-12-24/ 보존). "
            "07:25 세션이 닫혀 지금은 열린 캡차 화면이 없습니다."
        ),
    }
    tasks["naver-security"]["title"] = "네이버 로그인 차단 — QR 코드 로그인 대기"
    tasks["naver-security"]["detail"] = (
        "12-04부터 21일째 19:00 주문·리뷰 점검이 멈춰 있습니다. 12-23 23:26 영수증 보안 확인(해삼)은 통과했으나 "
        "네이버가 '이 환경에서는 로그인할 수 없어요'로 막았고, 일회용 번호 두 차례가 거절된 뒤 QR 코드 로그인에서 "
        "스캔 전 앱이 닫혔습니다. 시간 되실 때 QR 코드를 새로 띄워 드리면 로그인 후 밀린 내역을 바로 확인합니다."
    )
    tasks["ga4-sc"]["detail"] = (
        "GA4 보고서는 12-24에도 정상 로딩됐지만, Search Console 연결 권장 카드는 "
        "EZInvestDaily·maum-tarot 두 속성에 계속 미연결로 떠 있습니다."
    )
    tasks["amirer-sc"]["detail"] = (
        "속성은 Search Console 목록에 있지만 12-24 조회에서도 '접근 권한 없음'이라 검색 성과가 잡히지 않습니다(HTML 파일 인증 방식)."
    )
    tasks["sajulens-ga4"]["detail"] = (
        "12-18 23:22 saju-web PR #4 머지로 sajulens.kr 페이지에 GA4 측정 태그가 붙었지만, "
        "12-24 확인에서도 이 Google 계정의 GA4 계정 4개·속성 어디에도 사주렌즈 웹 속성·스트림이 보이지 않아 수치가 잡히지 않습니다. "
        "측정 ID가 어느 계정 속성인지 확인이 필요합니다."
    )
    tasks["pickmind-ads"]["detail"] = (
        "pickmind.kr·onulmaumtarot.kr·sajulens.kr·babyready.kr 4곳이 'Needs attention · Low value content'"
        "(Ads.txt Not found), tokenpilot.tistory.com도 12-22 17:59 재심사 미승인으로 'Needs attention · Low value content'이고, "
        "naejipmaryeon.tistory.com만 'Getting ready'입니다."
    )
    data["tasks"] = [tasks[k] for k in [
        "adsense-review", "tistory-publish-captcha", "naver-security", "child-register", "review-mega",
        "ga4-sc", "amirer-sc", "sajulens-ga4", "pickmind-ads",
    ]]

    # ---------- links ----------
    for link in data["links"]:
        if link["label"] == "국립항공박물관 산책":
            link["icon"] = "🏛️"
            link["label"] = "서울공예박물관 산책"
            link["sub"] = "오늘 걷기 코스 · 지도"
            link["url"] = "https://maps.google.com/?cid=3229219579090202110"

    # ---------- footer ----------
    data["footer"]["nextUpdates"] = [
        {"time": "오늘 11:30", "label": "어린이집 대기 현황 점검"},
        {"time": "오늘 19:00", "label": "네이버 주문·리뷰 점검(로그인 차단)"},
        {"time": "오늘 22:30", "label": "손목닥터9988 포인트 알림"},
        {"time": "내일 06:23", "label": "아침 브리핑"},
        {"time": "내일 07:00", "label": "티스토리 블로그 자동 발행"},
    ]

    SRC.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("dashboard.json 갱신 완료 (2026-12-24)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
