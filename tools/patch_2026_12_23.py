#!/usr/bin/env python3
"""2026-12-23(수) 비서실 대시보드 일일 갱신 패치.

dashboard.json 을 읽어 오늘 확인한 값으로 갱신합니다.
실행: python3 tools/patch_2026_12_23.py && python3 tools/sync_fallback.py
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
    meta["updatedAt"] = "2026-12-23T07:50:00+09:00"
    meta["updatedDateLabel"] = "2026년 12월 23일 (수)"
    meta["updatedTimeLabel"] = "07:50"
    meta["sourceNote"] = (
        "2026-12-23 07:34~07:50 직접 점검 — 티스토리 77건(오늘 /79 공개 발행) · "
        "운영 사이트 5곳(사주 오늘 자 05:48 반영) · Search Console·AdSense·GA4 조회 · "
        "어린이집 11곳(12-22 수치) · 흐림 1~8℃ · 국립항공박물관 실내 코스"
    )

    # ---------- kpis ----------
    kpis = {k["id"]: k for k in data["kpis"]}
    kpis["blog"]["value"] = "77"
    kpis["blog"]["sub"] = "색인 93건 · 노출 397회 · 방문 430명(12-23 확인)"
    kpis["sites"]["sub"] = "5곳 모두 200 정상 · 사주 운세 오늘 자 05:48 반영"
    kpis["daycare"]["sub"] = "명일로 9곳 · 진황도로 2곳 · 대기 619명"
    kpis["naver"]["sub"] = "12-03 확인 기준 · 조회 20일 차단"
    kpis["schedule"]["sub"] = "06:32 브리핑 · 07:15 티스토리 발행 완료 · 22:30 손목닥터"

    # ---------- blog ----------
    blog = data["blog"]
    blog["totalPosts"] = 77
    blog["latest"] = {
        "date": "2026-12-23T07:15:50+09:00",
        "dateLabel": "2026.12.23 07:15",
        "title": "비트코인 4만8천달러 돌파…앤트로픽 양자 연구에 숏 스퀴즈, 23일 PCE·25일 옵션 만기",
        "url": "https://tokenpilot.tistory.com/79",
        "category": "코인 뉴스",
        "series": "정기 실행",
        "verified": "RSS 제목·발행 시각(07:15:50)·sitemap(/79) 확인",
    }

    stats = {s["label"]: s for s in blog["stats"]}
    stats["누적 발행"]["value"] = "77"
    stats["누적 발행"]["hint"] = "2026-12-23 07:15 기준 · 12-23 정기 실행(/79) 공개 발행(캡차 없이 1회 통과)"
    stats["누적 발행"]["trend"] = "up"
    stats["색인된 페이지"]["value"] = "93"
    stats["색인된 페이지"]["hint"] = "미색인 16건 · 12-18 갱신 보고서(12-23 확인)"
    stats["검색 노출"]["value"] = "397"
    stats["검색 노출"]["hint"] = "최근 3개월(11/16~12/20) · 클릭 4 · CTR 1%"
    stats["검색 노출"]["trend"] = "up"
    stats["평균 순위"]["value"] = "12.6"
    stats["평균 순위"]["hint"] = "최근 3개월 (12-22 12.7 → 12.6)"
    stats["평균 순위"]["trend"] = "up"
    stats["GA4 활성 사용자"]["value"] = "430"
    stats["GA4 활성 사용자"]["hint"] = "최근 28일 · 07:30 조회(7일 249명·조회 266회)"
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
        "robots.txt 차단 3·기타 4xx 1이고, 12-23 07:17 조회에서도 같은 값이었습니다."
    )

    sc = blog["searchConsole"]
    sc["period"] = "최근 3개월 (2026-11-16 ~ 12-20 데이터)"
    sc["clicks"] = 4
    sc["impressions"] = 397
    sc["ctr"] = "1%"
    sc["avgPosition"] = 12.6
    sc["topQueries"] = [
        {"query": "델 실적발표 시간", "clicks": 1, "impressions": 4},
        {"query": "델 실적발표일", "clicks": 0, "impressions": 24},
        {"query": "델 실적 발표 시간", "clicks": 0, "impressions": 6},
        {"query": "마이크론 실적 발표 시간", "clicks": 0, "impressions": 6},
        {"query": "dell 실적 발표 시간", "clicks": 0, "impressions": 5},
        {"query": "브로드컴 실적발표 시간", "clicks": 0, "impressions": 4},
        {"query": "업비트 상장빔", "clicks": 0, "impressions": 4},
        {"query": "오라클 실발 날짜", "clicks": 0, "impressions": 3},
        {"query": "브로드컴 실적 발표 시간", "clicks": 0, "impressions": 3},
        {"query": "dell 실적발표일", "clicks": 0, "impressions": 3},
    ]
    sc["note"] = (
        "12-23 07:17~07:44 조회: 최근 3개월 노출 397·클릭 4·CTR 1%·평균 12.6위 — 12-22(392·4·1%·12.7)보다 "
        "노출 5건 늘고 평균 순위는 0.1단 올랐습니다. 데이터 구간이 12/20까지로 하루 늘었고 클릭은 4건 "
        "그대로입니다. 상위 검색어 상위 10개 순위는 전날과 같습니다."
    )

    ga = blog["ga4"]
    ga["property"] = "EZInvestDaily · 12-23 조회"
    ga["last28"] = {"activeUsers": 430, "views": 592, "sessions": None, "organic": None, "direct": None}
    ga["last7"] = {"activeUsers": 249, "views": 266, "sessions": None, "organic": None, "direct": None}
    ga["note"] = (
        "12-23 07:30~07:44 GA4 정상 로딩(속성 선택기에서 EZInvestDaily 직접 선택). 최근 28일 활성 430명"
        "(+900.0%)·이벤트 2.1K(+400.0%)·조회 592회(+311.1%)(12-22 388·2K·553 → 활성 +42·조회 +39), "
        "최근 7일 활성 249명(+162.1%)·이벤트 1K(+110.9%)·조회 266회(+91.4%)(12-22 228·942·245). "
        "7일 국가 한국 52(7.1%)·미국 42·독일 29·인도 22·영국 17·일본 17·폴란드 16, 도시 서울 23·"
        "프랑크푸르트 21·스기나미 17·바르샤바 15·애스펀 8·부쿠레슈티 6·고양 3. 세션 채널 Direct 224"
        "(+202.7%)·Organic Search 32(+5.9%)·Organic Social 2·Referral 2, 소스 (direct)/(none) 224·"
        "daum/organic 30·suimsoft-lab.github.io/referral 2·t.co/referral 2·google/organic 1·bing/organic 1. "
        "GA4–Search Console 속성 연결은 계속 미연결입니다."
    )
    ga["stale"] = False
    ga["checkedAt"] = "2026-12-23 07:30"
    ga["status"] = "정상"

    ads = blog["adsense"]
    ads["status"] = "Needs attention · Low value content"
    ads["result"] = "12-22 17:59 KST 재심사 다시 미승인 — 추가 보강·재신청 여부 성학 님 결정 대기"
    ads["days"] = 10
    ads["since"] = "2026-12-13"
    ads["adsTxt"] = "Not applicable"
    ads["updated"] = "2026-12-22 17:59"
    ads["note"] = (
        "12-13 09:28 성학 님 지시로 고정 페이지·공지를 보강하고 재심사를 요청해 'Getting ready'로 돌아갔으나, "
        "12-22 17:59 KST에 'Needs attention · Low value content'로 다시 미승인 판정됐습니다(요청 후 9일 경과, "
        "이전 신청은 25일 소요). 12-23 07:15 재확인에서도 상태·Ads.txt(Not applicable)·마지막 업데이트"
        "(12-22 17:59)가 그대로입니다. 추가 보강 후 재신청할지는 성학 님 결정이 필요합니다. 같은 계정 사이트 "
        "5곳은 상태 변동이 없습니다."
    )
    for o in ads["others"]:
        if o["site"] == "naejipmaryeon.tistory.com":
            o["status"] = "Getting ready"
            o["adsTxt"] = "Not applicable"
            o["change"] = "12-02 이후 동일"

    blog["recentPosts"] = [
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
        {
            "date": "2026.12.18",
            "title": "마이크론 실적 발표 결과: 매출 636억 달러로 예상 상회했지만 시간외 6.8% 하락한 이유",
            "url": "https://tokenpilot.tistory.com/72",
            "category": "미국 주식",
            "source": "12-18 08:18 별도 작업",
        },
    ]

    blog["notices"] = [
        "Search Console·AdSense는 2026-12-23 07:15~07:46에 Google 계정으로 직접 확인했습니다. 티스토리 노출·클릭·평균 순위는 최근 3개월(11/16~12/20) 값이고, 색인 수치는 12/18 갱신 보고서(93/16) 기준입니다. 사이트 3곳의 노출·클릭은 최근 3개월(9/21~12/20) 값입니다.",
        "AdSense: tokenpilot.tistory.com은 12-13 09:28 재심사 요청 후 12-22 17:59 KST에 'Needs attention · Low value content'로 다시 미승인 판정됐습니다(요청 후 9일 경과, Ads.txt Not applicable). 추가 보강·재신청 여부는 성학 님 결정이 필요합니다. 같은 계정 사이트 6곳 중 승인(Ready)된 곳은 아직 없고 naejipmaryeon.tistory.com만 'Getting ready'입니다.",
        "GA4: 12-23 07:30~07:48 조회 — 정상 로딩. 최근 28일 활성 430명·조회 592회(7일 249명·266회)로 12-22(388·553 / 228·245)보다 늘었고, onulmaumtarot.kr는 28일 활성 411명·조회 931회(7일 37명·52회, 12-22 416·942 / 64·106에서 감소)입니다. sajulens.kr은 12-18 PR #4로 사이트에 GA4 태그가 추가됐지만 이 계정의 GA4 계정 4개·속성 어디에도 사주렌즈 웹 속성·스트림이 없어 수치가 잡히지 않습니다. pickmind.kr·amirer21.github.io·eu-spoon.vercel.app은 이 계정에 GA4 속성이 없습니다.",
        "Search Console은 onulmaumtarot.kr·sajulens.kr·pickmind.kr 3곳만 소유권이 확인돼 있고(3개월 클릭 180·노출 3,977·평균 11.4 / 19·169·22.0 / 39·106·23.3), amirer21.github.io는 속성 목록에는 있으나 12-23 조회에서도 '접근 권한 없음'이었습니다. eu-spoon.vercel.app은 속성 목록에 없습니다.",
        "누적 77건은 12-23 07:15:50 정기 실행(/79, 코인 뉴스)이 캡차 없이 한 번에 공개 발행되며 12-22 12:08 /78·08:16 /77에 이어 더해진 수입니다(게시글 77개, sitemap 최대 /79).",
        "sajulens.kr/fortune/daily/는 12-23 07:35 조회에서 '2026년 12월 23일 (수) 신미(辛未)일' 자가 정상 반영돼 있었습니다. Daily fortune rebuild 정기 실행(run 51166221027)이 05:48:57~05:50 KST에 성공했습니다(예정 00:15보다 약 5시간 34분 지연). 지시대로 수동 재빌드는 하지 않았습니다. saju-web #5·maum-tarot #4(셀프 환불) PR은 계속 draft 미머지이고, PickMind #2·#3와 saju-web #6·maum-tarot #5·#6는 12-22 병합됐습니다.",
    ]

    # ---------- websites ----------
    websites = blog["websites"]
    websites["checkedAt"] = "2026-12-23 07:34"
    websites["summary"] = {"total": 5, "online": 5, "avgMs": 419}
    websites["note"] = (
        "접속 상태·응답 속도는 2026-12-23 07:34 KST에 직접 조회한 값이고(리다이렉트 포함·1회 측정), "
        "Google 검색(Search Console)·애드센스·GA4도 같은 날 07:15~07:48에 Google 계정으로 직접 확인했습니다. "
        "노출·클릭·평균 순위는 최근 3개월(티스토리는 11/16~12/20 데이터, 사이트는 9/21~12/20) 값이고, "
        "색인 수치는 12/18 갱신 보고서 기준입니다. "
        "5곳 모두 HTTP 200으로 응답했고 sajulens.kr의 오늘의 운세는 05:48:57~05:50 정기 재빌드 성공으로 "
        "12-23(수) 신미일 자로 반영됐습니다(예정 00:15보다 약 5시간 34분 늦음). "
        "12-22에는 saju-web #6(2027 신년운세 전용 랜딩·홈 상단 배너, 11:28), maum-tarot #5·#6"
        "(2027 신년 타로 홈 상단·심야 판독기 팝업 제거, 11:28·13:59), PickMind #2·#3(새해 다짐 테스트·"
        "궁합 공유 강조, 11:26·13:58)가 병합됐고, amirer21.github.io에는 12-22 08:35 Claude Opus·"
        "Sonnet 5.6 API 가이드(#195·#196)가 올라왔습니다. eu-spoon 마지막 푸시는 12-21 00:16 그대로입니다. "
        "onulmaumtarot.kr 180클릭·3,977노출(179·3,929에서 증가)·4.5%·11.4위, "
        "sajulens.kr 19·169·11.2%·22.0위, pickmind.kr 39·106·36.8%·23.3위입니다. "
        "saju-web #5·maum-tarot #4 PR은 계속 draft 미머지입니다."
    )

    sites = {s["id"]: s for s in websites["sites"]}

    am = sites["amirer21"]
    am["status"] = 200
    am["ms"] = 134
    am["content"] = {
        "label": "최신 글",
        "title": "Claude Opus 5.6·Sonnet 5.6 출시: API 가격과 전환 전 확인할 변경점",
        "meta": "2026-12-22 08:35 푸시 · Pages 배포 성공",
        "url": "https://amirer21.github.io/ko/2026/ai/claude-opus-sonnet-5-6-api-migration-guide/",
    }
    am["github"] = {
        "push": "2026-12-22 08:35",
        "commit": "docs: add Claude Opus and Sonnet 5.6 API migration guide (#196)",
        "ci": "Pages 배포 성공",
        "ciTone": "green",
        "ciAt": "2026-12-22 08:36",
    }
    am["searchConsole"] = {
        "registered": False,
        "status": "미등록",
        "note": "속성은 목록에 있으나 12-23 조회에서도 접근 권한 없음(소유권 미인증)",
    }

    eu = sites["euspoon"]
    eu["status"] = 200
    eu["ms"] = 111
    eu["content"]["meta"] = "2026-12-23 07:34 확인 · 마지막 푸시 12-21 00:16"
    eu["github"] = {
        "push": "2026-12-21 00:16",
        "commit": "feat: manage and persist ingredient records",
        "ci": "Vercel 자동 배포",
        "ciTone": "slate",
        "ciAt": None,
    }

    ta = sites["tarot"]
    ta["status"] = 200
    ta["ms"] = 722
    ta["content"] = {
        "label": "콘텐츠",
        "title": "무료 연애 타로·오늘의 타로 메인 화면과 2027 신년 타로 상단 노출",
        "meta": "2026-12-23 07:34 확인 · 마지막 푸시 12-22 13:59(PR #6 심야 판독기 팝업 제거)",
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
        "period": "2026-09-21~12-20",
        "clicks": 180,
        "impressions": 3977,
        "ctr": "4.5%",
        "avgPosition": 11.4,
        "indexed": 133,
        "notIndexed": 94,
        "indexUpdated": "2026-12-18",
    }
    ta["analytics"] = {
        "status": "ok",
        "property": "maum-tarot",
        "activeUsers28d": 411,
        "activeUsers7d": 37,
        "views28d": 931,
        "views7d": 52,
        "views28dShort": False,
        "note": (
            "12-23 07:46~07:48 조회 — 28일 활성 411명(+48.4%)·조회 931회(-34.8%)·이벤트 3.5K(-11.8%), "
            "7일 활성 37명(-74.3%)·조회 52회(-86.4%)·이벤트 193(-84.8%, 12-22 64·106·383에서 감소). "
            "7일 세션 채널은 Direct 31·Organic Search 9·AI Assistant 1·Organic Social 0, "
            "7일 국가 한국 13·미국 8·영국 5·중국 3·독일 2·호주 1·홍콩 1입니다."
        ),
        "asOf": "2026-12-23 07:48 조회",
    }

    sa = sites["sajulens"]
    sa["status"] = 200
    sa["ms"] = 355
    sa["content"] = {
        "label": "운세",
        "title": "띠별 오늘의 운세 2026년 12월 23일 (수) 정상 반영 — 신미일",
        "meta": "07:35 확인 · Daily fortune rebuild 05:48:57~05:50 성공(예정 00:15보다 약 5시간 34분 지연)",
        "url": "https://sajulens.kr/fortune/daily/",
    }
    sa["github"] = {
        "push": "2026-12-22 11:28",
        "commit": "PR #6 2027 신년운세 전용 랜딩·홈 상단 배너 머지",
        "ci": "12-23 05:50 정기 실행 성공 · 오늘 자 반영",
        "ciTone": "green",
        "ciAt": "2026-12-23 05:50",
    }
    sa["searchConsole"] = {
        "registered": True,
        "property": "sajulens.kr",
        "period": "2026-09-21~12-20",
        "clicks": 19,
        "impressions": 169,
        "ctr": "11.2%",
        "avgPosition": 22.0,
        "indexed": 27,
        "notIndexed": 33,
        "indexUpdated": "2026-12-18",
    }
    sa["analytics"] = {
        "status": "미연결",
        "note": "12-18 23:22 PR #4로 GA4 측정 태그가 사이트에 붙었지만(12-23 확인), 이 계정의 GA4 속성 목록(계정 4개)에는 사주렌즈 웹 속성·스트림이 없어 수치가 잡히지 않습니다.",
    }

    pi = sites["pickmind"]
    pi["status"] = 200
    pi["ms"] = 774
    pi["content"] = {
        "label": "콘텐츠",
        "title": "'PickMind 심리 테스트' 메인과 결산·연애 테스트 노출",
        "meta": "2026-12-23 07:34 확인 · 마지막 푸시 12-22 13:58(PR #3 머지)",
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
        "period": "2026-09-21~12-20",
        "clicks": 39,
        "impressions": 106,
        "ctr": "36.8%",
        "avgPosition": 23.3,
        "indexed": 6,
        "notIndexed": 2,
        "indexUpdated": "2026-12-18",
    }

    # ---------- daycare ----------
    dc = data["daycare"]
    dc["checkedAt"] = "2026-12-22 11:33"
    dc["comparedTo"] = "2026-12-21"
    dc["summary"]["waitingTotal"] = 619
    dc["summary"]["note"] = (
        "0세반 정원에 여유가 있는 곳 6곳: 행복한(5자리, 단 전체 16/16 만실), 길동새순(3), "
        "구립둔촌·이루니키즈(각 2), 엔젤·구립둔촌푸르지오(각 1). 11곳 대기 합계는 619명(전일 621 → ▼2)."
    )
    waiting = {
        "엔젤어린이집": (33, -1),
        "구립둔촌어린이집": (205, 0),
        "사랑어린이집": (82, 0),
        "행복한어린이집": (14, 0),
        "예맘어린이집": (37, -1),
        "구립둔촌푸르지오어린이집": (87, 0),
        "길동새순어린이집": (18, 0),
        "구립길동어린이집": (62, 0),
        "이루니키즈어린이집": (80, 0),
        "아기랑놀이랑어린이집": (0, 0),
        "이큐어린이집": (1, 0),
    }
    for c in dc["centers"]:
        w, ch = waiting[c["name"]]
        c["total"]["waiting"] = w
        c["total"]["change"] = ch
    dc["note"] = (
        "12-22 11:33 점검(화요일)이 마지막 확인분입니다(오늘 12-23 11:30 회차는 실행 전). "
        "아이사랑 입소대기 신청 페이지의 지역 선택 위젯이 정상 작동해 서울특별시>강동구>명일로·진황도로로 직접 조회했고, "
        "정원·현원·대기·신학기 모집 인원을 모두 12-22 값으로 확인했습니다. "
        "11곳 모두 현원 변동이 없어 정보공시 0세반 재확인은 생략했고(엔젤 6/5·구립둔촌 6/4·사랑 9/9 만실·행복한 15/10·"
        "예맘 12/12 만실·둔촌푸르지오 6/5·길동새순 9/6·구립길동 6/6 만실·이루니키즈 6/4), "
        "대기 변동은 엔젤 34→33(▼1)·예맘 38→37(▼1)로 합계 621→619(▼2)이며 나머지 9곳은 변동 없습니다. "
        "신학기 모집 인원은 11곳 모두 변동 없습니다. 행복한어린이집은 전체 16/16 만실 유지(0세반 15/10)입니다. "
        "대기 인원은 전체 연령 합산입니다."
    )

    # ---------- naver ----------
    nv = data["naver"]
    nv["lastChecked"] = "2026-12-03 19:01"
    nv["nextCheck"] = "오늘 19:00 회차 — 보안 확인이 남아 있으면 다시 조회하지 못합니다"
    nv["blocked"]["days"] = 20
    nv["blocked"]["message"] = (
        "네이버 로그인 세션이 풀린 뒤 뜬 '영수증 보안 확인' 화면이 완료되지 않아 12-04부터 20일째 "
        "주문·리뷰 조회를 못 하고 있습니다. 12-22 12:19에 열어 둔 확인 창에서 정답 입력만 마치면 "
        "밀린 내역을 바로 이어서 확인합니다."
    )
    nv["note"] = (
        "포인트 기준: 구매 3,000원 이상은 텍스트 리뷰 50원, 사진·동영상 리뷰 150원. 3,000원 미만 주문은 적립 안내가 없습니다. "
        "12-22 19:00 점검도 보안 확인 대기로 조회하지 못했습니다(마지막 확인 12-03 19:01)."
    )

    # ---------- health ----------
    h = data["health"]
    h["date"] = "2026-12-23"
    h["dateLabel"] = "2026년 12월 23일 (수)"
    h["weather"] = {
        "place": "서울 강동구",
        "low": "1℃",
        "high": "8℃",
        "apparent": "1℃ (체감 2℃, 06:20)",
        "precip": "강수확률 42% · 주간 29% · 10시 8%·19시 7%",
        "sunrise": "07:43",
        "sunset": "17:17",
        "summary": "흐림, 1~8℃ · 10시·19시 이슬비 가능 · 특보 없음",
        "dust": {
            "level": "나쁨",
            "pm10": 53,
            "pm25": 45,
            "measuredAt": "06시 강동구 측정소",
            "outlook": "PM10 53·PM2.5 45㎍/㎥ — PM10은 '보통', PM2.5는 1시간 등급 '나쁨'(24시간 이동평균은 '보통'). 국립환경과학원 05시 예보는 오늘(12-23)·내일(12-24) 서울 PM10 '보통'·PM2.5 '나쁨' 예상. 서울시 대기오염 주의보·경보는 발령 없음.",
        },
        "advice": "현재(06:20) 흐림 1℃·체감 2℃, 낮 최고 8℃, 강수확률 42%로 10시·19시 무렵 약한 이슬비가 올 수 있습니다. 오늘·내일 서울 PM2.5가 '나쁨' 예보이고 강동구 06시 관측도 '나쁨'(45㎍/㎥)이라 야외 대신 실내 걷기 코스로 정했습니다. 기상특보는 없습니다(기상청 06:24 확인).",
    }
    h["course"] = {
        "name": "국립항공박물관 실내 관람 코스",
        "subtitle": "집 → 9호선 중앙보훈병원역 → 김포공항역(15정거장) → 4번 출구 → 지하 연결통로 → 국립항공박물관 1F 항공역사관 → 2F 항공산업관·실감영상관·항공탐구관 → 3F 항공생활관·기획전시실·항공도서관 → 4F 전망대",
        "steps": 8000,
        "distance": "약 5.2~6.7km, 약 6,600~8,500보(추정) · 확정 도보(집↔중앙보훈병원역 568m + 김포공항역↔박물관 758m)×2 약 2.65km(약 3,400보) + 실내 전시 동선 1.5~2시간 시속 1.5~2.0km 가정 2.5~4.0km(약 3,200~5,100보)",
        "open": "12월 23일 수요일 10:00~18:00(입장 마감 17:30) 정상 개관 · 매주 월요일 휴관 · 상설 전시 무료(체험·교육 프로그램은 별도) · 공식 홈페이지에 '2026. 12. 23 (수) 오늘은 개관일입니다' 표시 · 12-25 정상 운영, 12-28(월)·2027-01-01 휴관",
        "access": "집→중앙보훈병원역 도보 9분(568m) → 9호선 김포공항역 방면 15정거장 57~59분 → 김포공항역 4번 출구 → 도보 13분(758m·공식 안내 지하 연결통로 약 15분) → 총 81~83분, 약 38.3km · 대안 5호선 둔촌동역 출발 36정거장 약 91분 · 운임 미확인",
        "highlights": [
            "국립항공박물관 공식 홈페이지에서 12월 23일(수) '오늘은 개관일입니다'·10:00~18:00(입장 마감 17:30)·매주 월요일 휴관·상설 전시 무료를 확인했습니다. 서울 강서구 하늘길 177(공항동)에 있습니다.",
            "1F 항공역사관(실물 항공기·블랙이글스 T-50B), 2F 항공산업관·실감영상관·체험관·항공탐구관(2026-12-18부터 무료 개방), 3F 항공생활관·기획전시실·항공도서관, 4F 전망대(김포공항 활주로 조망)로 이어지는 전 구간 실내 동선입니다.",
            "현재 특별전 〈마지막 비행, 새로운 시작 – 대통령 전용기 HS-748〉이 3F 기획전시실에서 2026-08-11~2027-07-31 열립니다. 공식 안내 기준 상설 전시 관람은 약 1시간 30분~2시간입니다.",
            "확정 도보 구간(집↔중앙보훈병원역 + 김포공항역↔박물관 왕복) 약 2.65km(약 3,400보)에 실내 전시 동선 2.5~4.0km(약 3,200~5,100보)를 더해 약 5.2~6.7km·약 6,600~8,500보로 추정합니다(보폭 0.78m·시속 1.5~2.0km 가정, 공식 수치 아님). 서서 보는 시간이 많아 실제 걸음 수는 하한에 가까울 수 있습니다.",
            "오늘 서울 PM2.5는 '나쁨'(강동구 06시 45㎍/㎥)이고 내일(12-24)까지 이어진다는 예보라, 이동·관람 전 구간을 실내로 잡았습니다. 3F 야외쉼터·야외전시장은 야외이므로 짧게만 둘러보세요.",
        ],
        "mapUrl": "https://maps.google.com/?cid=11314562846522491845",
        "badge": "오늘 추천 · 미세먼지 실내",
    }
    h["indoor"] = {
        "name": "국립항공박물관 3F 항공도서관·4F 전망대(코스 중 휴식)",
        "hours": "박물관 10:00~18:00(입장 마감 17:30) · 매주 월요일 휴관 · 상설 전시 무료",
        "access": "코스와 같은 박물관 내부(3F 기획전시실 옆 항공도서관, 4F 전망대)",
        "reason": "오늘 코스가 이미 전 구간 실내라, 중간에 잠시 쉬어 갈 수 있는 3F 항공도서관과 김포공항 활주로를 내려다보는 4F 전망대를 휴식 지점으로 곁들였습니다.",
        "badge": "실내 휴식",
        "advice": "기온이 1~8℃이고 10시·19시 무렵 약한 이슬비가 가능하지만 PM2.5 '나쁨'이라 실내 관람으로 8,000보를 채우는 편이 좋습니다. 3F 야외쉼터·야외전시장은 바깥이므로 짧게만 둘러보세요.",
    }
    h["wrist"]["note"] = (
        "오늘 22:30 알림이 예정돼 있습니다. 국립항공박물관 실내 관람 코스 약 5.2~6.7km(6,600~8,500보 환산)로 "
        "8,000보에 닿을 수 있으니, 자정 전에 손목닥터9988에서 100p를 받아 두세요. 자정이 지나면 사라집니다."
    )
    h["note"] = (
        "날씨·대기질은 2026-12-23 06:20~06:24 아침 브리핑 조회 기준입니다. 날씨 Apple Weather, 대기질 AirKorea 06시 "
        "관측·강동구 측정소, 예보는 국립환경과학원 확인. 박물관 관람 시간·입장료·전시 구성은 공식 홈페이지, "
        "접근 경로·이동 시간은 Google Maps로 확인했고, 실내 도보 거리·걸음수는 가정에 따른 추정치입니다."
    )

    # ---------- schedule ----------
    sch = data["schedule"]
    sch["date"] = "2026-12-23"
    items = {i["action"]: i for i in sch["items"]}
    b = items["☀️ 아침 브리핑"]
    b["detail"] = "날씨·대기질·오늘 일정·8천보 코스(국립항공박물관 실내) 브리핑"
    b["today"] = "done"
    b["todayLabel"] = "오늘 완료"
    b["tone"] = "green"
    b["lastRun"] = "2026-12-23 06:32"

    t = items["🪙 티스토리 암호화폐 블로그 자동 운영"]
    t["detail"] = "공개 발행 완료 — /79 비트코인 4만8천달러 돌파·앤트로픽 양자 연구·숏 스퀴즈(캡차 없이 1회 통과)"
    t["today"] = "done"
    t["todayLabel"] = "발행 완료"
    t["tone"] = "green"
    t["lastRun"] = "2026-12-23 07:16"

    d = items["🖥️ 비서실 대시보드 일일 갱신"]
    d["detail"] = "사이트 5곳·블로그·어린이집·날씨 최신화 후 GitHub Pages 배포"
    d["today"] = "done"
    d["todayLabel"] = "오늘 완료"
    d["tone"] = "green"
    d["lastRun"] = "2026-12-23 07:50"

    k = items["🏫 명일로 어린이집 대기 현황 점검"]
    k["today"] = "upcoming"
    k["todayLabel"] = "11:30 예정"
    k["tone"] = "cyan"
    k["lastRun"] = "2026-12-22 11:33"

    n = items["🛍️ 네이버 주문 점검"]
    n["detail"] = "영수증 보안 확인 대기로 12-04부터 조회 못 함(20일째)"
    n["today"] = "blocked"
    n["todayLabel"] = "조회 차단"
    n["tone"] = "amber"
    n["lastRun"] = "2026-12-22 19:01"

    w = items["🏃 손목닥터9988 포인트 적립 알림"]
    w["today"] = "upcoming"
    w["todayLabel"] = "22:30 예정"
    w["tone"] = "cyan"
    w["lastRun"] = "2026-12-22 22:31"

    # ---------- tasks ----------
    tasks = {t["id"]: t for t in data["tasks"]}
    tasks["adsense-review"]["title"] = "AdSense 재심사 미승인 — 보강·재신청 결정 대기"
    tasks["adsense-review"]["status"] = "결정 대기"
    tasks["adsense-review"]["tone"] = "amber"
    tasks["adsense-review"]["detail"] = (
        "12-13 09:28 고정 페이지·공지 보강 후 재심사 요청 → 12-22 17:59 KST 'Needs attention · Low value content'로 "
        "다시 미승인 판정(요청 후 9일 경과, Ads.txt Not applicable). 추가 보강 후 재신청할지 성학 님 결정이 필요합니다."
    )
    tasks["naver-security"]["detail"] = (
        "12-04에 열린 확인 창이 끝나지 않아 19:00 주문·리뷰 점검이 20일째 멈춰 있습니다. "
        "12-22 12:19 핸드오버 카드에서 정답 입력만 마치면 밀린 내역을 바로 확인합니다."
    )
    tasks["ga4-sc"]["detail"] = (
        "GA4 보고서는 12-23에도 정상 로딩됐지만(속성 선택기에서 수동 선택), Search Console 연결 권장 카드는 "
        "EZInvestDaily·maum-tarot 두 속성에 계속 미연결로 떠 있습니다."
    )
    tasks["amirer-sc"]["detail"] = (
        "속성은 Search Console 목록에 있지만 12-23 조회에서도 '접근 권한 없음'이라 검색 성과가 잡히지 않습니다(HTML 파일 인증 방식)."
    )
    tasks["sajulens-ga4"]["detail"] = (
        "12-18 23:22 saju-web PR #4 머지로 sajulens.kr 페이지에 GA4 측정 태그가 붙었지만, "
        "이 Google 계정의 GA4 계정 4개·속성 어디에도 사주렌즈 웹 속성·스트림이 보이지 않아 수치가 잡히지 않습니다. "
        "측정 ID가 어느 계정 속성인지 확인이 필요합니다."
    )
    tasks["pickmind-ads"]["detail"] = (
        "pickmind.kr·onulmaumtarot.kr·sajulens.kr·babyready.kr 4곳이 'Needs attention · Low value content'"
        "(Ads.txt Not found), tokenpilot.tistory.com도 12-22 17:59 재심사 미승인으로 'Needs attention · Low value content'이고, "
        "naejipmaryeon.tistory.com만 'Getting ready'입니다."
    )
    data["tasks"] = [tasks[k] for k in [
        "adsense-review", "naver-security", "child-register", "review-mega",
        "ga4-sc", "amirer-sc", "sajulens-ga4", "pickmind-ads",
    ]]

    # ---------- links ----------
    for link in data["links"]:
        if link["label"] == "스타필드 시티 위례 산책":
            link["icon"] = "✈️"
            link["label"] = "국립항공박물관 산책"
            link["sub"] = "오늘 걷기 코스 · 지도"
            link["url"] = "https://maps.google.com/?cid=11314562846522491845"

    # ---------- footer ----------
    data["footer"]["nextUpdates"] = [
        {"time": "오늘 11:30", "label": "어린이집 대기 현황 점검"},
        {"time": "오늘 19:00", "label": "네이버 주문·리뷰 점검(조회 차단)"},
        {"time": "오늘 22:30", "label": "손목닥터9988 포인트 알림"},
        {"time": "내일 06:23", "label": "아침 브리핑"},
        {"time": "내일 07:00", "label": "티스토리 블로그 자동 발행"},
    ]

    SRC.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("dashboard.json 갱신 완료 (2026-12-23)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
