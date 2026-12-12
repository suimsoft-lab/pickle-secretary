#!/usr/bin/env python3
"""2026-12-13 일일 갱신 패치.

dashboard.json 을 12-13 점검 결과로 갱신합니다.
- 5개 운영 사이트 HTTP·최신 콘텐츠·GitHub 배포 상태
- Search Console(속성별 28일/3개월)·GA4(28일·7일)·AdSense 상태
- 티스토리 누적 58건(/58) 및 AdSense 심사 결과(Low value content)
- 어린이집 12-12 최신 수치, 오늘(12-13) 날씨·걷기 코스·일정
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "data" / "dashboard.json"

data = json.loads(SRC.read_text(encoding="utf-8"))

# ---------------------------------------------------------------- meta
data["meta"].update(
    {
        "updatedAt": "2026-12-13T08:12:00+09:00",
        "updatedDateLabel": "2026년 12월 13일 (일)",
        "updatedTimeLabel": "08:12",
        "sourceNote": "2026-12-13 07:36~08:10 직접 점검 — 티스토리 58건 · 운영 사이트 5곳(구글 검색·GA4·애드센스 포함) · 어린이집 11곳(12-12 수치)",
    }
)

# ---------------------------------------------------------------- kpis
kpi = {k["id"]: k for k in data["kpis"]}
kpi["blog"]["value"] = "58"
kpi["blog"]["sub"] = "색인 59건 · 노출 276회 · 방문 172명"
kpi["sites"]["sub"] = "5곳 모두 200 정상 · 사주 운세 오늘 반영"
kpi["daycare"]["sub"] = "명일로 9곳 · 진황도로 2곳 · 대기 624명"
kpi["naver"]["sub"] = "12-03 확인 기준 · 조회 10일 차단"
kpi["schedule"]["sub"] = "06:23 브리핑 · 07:00 발행 · 22:30 손목닥터"

# ---------------------------------------------------------------- blog
blog = data["blog"]
blog["totalPosts"] = 58
blog["latest"] = {
    "date": "2026-12-13T07:10:29+09:00",
    "dateLabel": "2026.12.13 07:10",
    "title": "네이버 두나무 합병, 12월 16일 공정위 전원회의…'거래소 지분 20%'와 남은 3관문",
    "url": "https://tokenpilot.tistory.com/58",
    "category": "가상자산 정책·세금",
    "series": "정기 실행",
    "verified": "RSS 제목·발행 시각(07:10:29)과 공개 페이지 일치 확인",
}

stats = {s["label"]: s for s in blog["stats"]}
stats["누적 발행"]["value"] = "58"
stats["누적 발행"]["hint"] = "2026-12-13 07:10 기준 · 오늘 1건"
stats["색인된 페이지"]["hint"] = "미색인 14건 · 12-07 보고서 기준(12-13 재확인 동일)"
stats["검색 노출"]["value"] = "276"
stats["검색 노출"]["hint"] = "최근 28일(11/16~12/10) · 클릭 1 · CTR 0.4%"
stats["평균 순위"]["value"] = "14.2"
stats["평균 순위"]["hint"] = "최근 28일 (12-12 13.7위)"
stats["GA4 활성 사용자"]["value"] = "172"
stats["GA4 활성 사용자"]["hint"] = "최근 28일 · 12-13 07:55 기준"

blog["indexing"]["note"] = (
    "12-07 보고서의 색인 59건·미색인 14건이 12-13 조회에서도 그대로입니다. "
    "미색인 사유는 대체 페이지(정규 태그) 5·발견됨-색인 안 됨 5·robots.txt 차단 2·기타 4xx 1·크롤링됨-색인 안 됨 1입니다."
)

blog["searchConsole"] = {
    "period": "최근 28일 (2026-11-16 ~ 12-10 데이터)",
    "clicks": 1,
    "impressions": 276,
    "ctr": "0.4%",
    "avgPosition": 14.2,
    "topQueries": [
        {"query": "델 실적발표일", "clicks": 0, "impressions": 24},
        {"query": "델 실적 발표 시간", "clicks": 0, "impressions": 6},
        {"query": "dell 실적 발표 시간", "clicks": 0, "impressions": 5},
        {"query": "델 실적발표 시간", "clicks": 1, "impressions": 4},
        {"query": "브로드컴 실적발표 시간", "clicks": 0, "impressions": 4},
        {"query": "브로드컴 실적 발표 시간", "clicks": 0, "impressions": 3},
        {"query": "dell 실적발표일", "clicks": 0, "impressions": 3},
        {"query": "5월 연휴", "clicks": 0, "impressions": 2},
        {"query": "5월 공휴일", "clicks": 0, "impressions": 2},
        {"query": "한국 5월 공휴일", "clicks": 0, "impressions": 2},
    ],
    "note": (
        "12-13 07:44 조회(상위 10개·총 15개 검색어): 28일 노출 276·클릭 1·평균 14.2위로 "
        "12-12(264·13.7위)보다 노출 12회 늘고 순위는 조금 내렸습니다. 데이터는 12/10까지입니다."
    ),
}

blog["ga4"] = {
    "property": "EZInvestDaily",
    "last28": {"activeUsers": 172, "views": 407, "sessions": 269, "organic": None, "direct": None},
    "last7": {"activeUsers": 61, "views": 108, "sessions": 85, "organic": None, "direct": None},
    "note": (
        "12-13 07:55 GA4 정상 로딩(오늘은 지연 없음). 최근 28일 활성 172명·조회 407회(신규 169명), "
        "최근 7일 활성 61명·조회 108회(신규 54명)입니다. 28일 신규 유입은 Direct 92·Organic Search 75·"
        "Referral 1·Organic Social 1이고, 7일은 Direct 32·Organic Search 21·Organic Social 1입니다. "
        "GA4–Search Console 연결 카드는 여전히 미연결입니다."
    ),
}

blog["adsense"] = {
    "site": "tokenpilot.tistory.com",
    "status": "Needs attention · Low value content",
    "result": "Low value content로 미승인 (신청 25일 만에 결과)",
    "days": 25,
    "since": "2026-11-17",
    "adsTxt": "Not applicable",
    "updated": "2026-12-12 19:04",
    "note": (
        "12-12 19:04에 'Getting ready'에서 'Needs attention · Low value content'로 바뀌었습니다"
        "(12-13 07:47 재확인). 재심사 요청 여부는 성학 님 결정 사항이라 아무 버튼도 누르지 않았습니다. "
        "같은 계정 사이트 5곳도 그대로 'Low value content'이고, 승인(Ready)된 사이트는 아직 없습니다."
    ),
    "others": [
        {"site": "pickmind.kr", "status": "Needs attention · Low value content", "adsTxt": "Not found", "change": "11-24 이후 동일"},
        {"site": "onulmaumtarot.kr", "status": "Needs attention · Low value content", "adsTxt": "Not found", "change": "11-15 이후 동일"},
        {"site": "sajulens.kr", "status": "Needs attention · Low value content", "adsTxt": "Not found", "change": "11-04 이후 동일"},
        {"site": "babyready.kr", "status": "Needs attention · Low value content", "adsTxt": "Not found", "change": "12-03 이후 동일(12-09 'Authorized' 표기에서 되돌아감)"},
        {"site": "naejipmaryeon.tistory.com", "status": "Getting ready", "adsTxt": "Not applicable", "change": "12-02 이후 동일"},
    ],
}

blog["recentPosts"] = [
    {"date": "2026.12.13", "title": "네이버 두나무 합병, 12월 16일 공정위 전원회의…'거래소 지분 20%'와 남은 3관문", "url": "https://tokenpilot.tistory.com/58", "category": "가상자산 정책·세금", "source": "정기 실행"},
    {"date": "2026.12.12", "title": "오라클 실적발표 한국시간 12월 15일 오전 7시: 2분기 예상치·RPO·시나리오 정리", "url": "https://tokenpilot.tistory.com/57", "category": "미국 주식", "source": "12-12 08:15 별도 작업"},
    {"date": "2026.12.12", "title": "업비트 신규 상장 코인 왜 급락하나…'상장빔' 뒤 30일 -33% '설거지' 구조와 확인할 4가지", "url": "https://tokenpilot.tistory.com/56", "category": "코인 뉴스", "source": "정기 실행"},
    {"date": "2026.12.11", "title": "연준 금리 인상 4.00~4.25%와 11월 CPI 3.7%: 점도표·증시 급락 정리", "url": "https://tokenpilot.tistory.com/55", "category": "미국 주식", "source": "12-11 08:14 별도 작업"},
    {"date": "2026.12.11", "title": "미국 11월 CPI 3.7%·근원 2.9% 예상 부합…비트코인 4만7천달러 급락, 5만달러 회복 조건 3가지", "url": "https://tokenpilot.tistory.com/54", "category": "코인 뉴스", "source": "정기 실행"},
    {"date": "2026.12.10", "title": "브로드컴 실적 발표 결과(한국시간 12/10): 매출 354억 달러·AI 매출 223억 달러, 1분기 가이던스 387억 달러", "url": "https://tokenpilot.tistory.com/53", "category": "미국 주식", "source": "12-10 08:13 별도 작업"},
]

blog["notices"] = [
    "Search Console·GA4·AdSense 수치는 2026-12-13 07:44~07:58에 Google 계정으로 직접 확인했습니다. 노출·클릭·평균 순위는 최근 28일(11/16~12/10) 값이고, 색인 수치는 12/7 갱신 보고서 기준입니다.",
    "AdSense: tokenpilot.tistory.com이 신청 25일 만인 12-12 19:04에 'Needs attention · Low value content'로 바뀌었습니다(그전까지 Getting ready). 재심사 요청은 성학 님 결정 사항이라 누르지 않았고, 같은 계정 사이트 6곳 중 승인(Ready)된 곳은 아직 없습니다.",
    "GA4: 티스토리 28일 활성 172명·조회 407회(7일 61명·108회), onulmaumtarot.kr 28일 활성 385명·조회 1,438회(7일 93명·302회)입니다. sajulens.kr·pickmind.kr·amirer21.github.io·eu-spoon.vercel.app은 이 계정에 GA4 속성이 없습니다.",
    "Search Console은 onulmaumtarot.kr·sajulens.kr·pickmind.kr 3곳만 소유권이 확인돼 있고, amirer21.github.io는 속성은 있으나 소유권 미인증(12-13 재확인), eu-spoon.vercel.app은 속성이 없습니다.",
    "누적 58건은 12-13 07:00 정기 실행이 네이버·두나무 기업결합 심사 글(/58)을 공개 발행한 결과입니다. 12-12 08:15에 올라온 오라클 실적 프리뷰(/57)도 함께 반영했습니다.",
]

# ---------------------------------------------------------------- websites
websites = blog["websites"]
websites["checkedAt"] = "2026-12-13 07:36"
websites["summary"] = {"total": 5, "online": 5, "avgMs": 550}
websites["note"] = (
    "접속 상태·응답 속도는 2026-12-13 07:36 KST에 직접 조회한 값이고(리다이렉트 포함·1회 측정), "
    "Google 검색(Search Console)·방문(GA4)·애드센스 상태도 같은 날 07:44~07:58에 Google 계정으로 직접 확인했습니다. "
    "노출·클릭·평균 순위는 최근 3개월(티스토리는 11/16~12/10인 28일) 값이고, 색인 수치는 12/7 갱신 보고서 기준입니다. "
    "sajulens.kr은 오늘 새벽 06:27 수동 재빌드로 12/13(일) 신유일 운세가 정상 반영됐습니다."
)

sites = {s["id"]: s for s in websites["sites"]}

# amirer21
s = sites["amirer21"]
s["ms"] = 136
s["content"] = {
    "label": "최신 글",
    "title": "GPT-6.3 Astra 출시: 영상·오디오 이해, Persistent mode와 API 비용",
    "meta": "2026-12-12 08:18 발행(#185)",
    "url": "https://amirer21.github.io/ko/2026/ai/gpt-6-3-astra-persistent-video-api-guide/",
}
s["github"] = {
    "push": "2026-12-12 08:20",
    "commit": "docs: add GPT-6.3 Astra persistent mode and video API guide (#185)",
    "ci": "Pages 배포 성공",
    "ciTone": "green",
    "ciAt": "2026-12-12 08:21",
}

# eu-spoon
s = sites["euspoon"]
s["ms"] = 250
s["content"] = {
    "label": "화면",
    "title": "비회원 시작 화면까지 정상 렌더링 (이유식 식단·기록)",
    "meta": "2026-12-13 00:37 재료 큐브 안내·릴리스 노트 배포",
    "url": "https://eu-spoon.vercel.app/",
}
s["github"] = {
    "push": "2026-12-13 00:37",
    "commit": "feat: add ingredient cube preparation guides and release notes",
    "ci": "Vercel 자동 배포",
    "ciTone": "slate",
    "ciAt": None,
}

# tarot
s = sites["tarot"]
s["ms"] = 730
s["github"] = {
    "push": "2026-11-17 21:55",
    "commit": "Add Coupang banner below card selection",
    "ci": "Actions 없음",
    "ciTone": "slate",
    "ciAt": None,
}
s["searchConsole"] = {
    "registered": True,
    "property": "onulmaumtarot.kr",
    "period": "2026-09-11~12-10",
    "clicks": 147,
    "impressions": 3458,
    "ctr": "4.3%",
    "avgPosition": 11.8,
    "indexed": 136,
    "notIndexed": 91,
    "indexUpdated": "2026-12-07",
}
s["analytics"] = {
    "status": "ok",
    "property": "maum-tarot",
    "activeUsers28d": 385,
    "activeUsers7d": 93,
    "views28d": 1438,
    "views7d": 302,
    "views28dShort": False,
}

# sajulens
s = sites["sajulens"]
s["ms"] = 334
s["content"] = {
    "label": "운세",
    "title": "띠별 오늘의 운세 2026년 12월 13일 (일) 신유일 — 정상 반영",
    "meta": "07:37 확인 · 06:27 수동 재빌드 성공",
    "url": "https://sajulens.kr/fortune/daily/",
}
s["github"] = {
    "push": "2026-11-17 21:54",
    "commit": "feat: place Coupang banner below free fortune submit button",
    "ci": "12-13 06:27 수동 재실행 성공 · 정기 크론 00:15 미실행",
    "ciTone": "green",
    "ciAt": "2026-12-13 06:27",
}
s["searchConsole"] = {
    "registered": True,
    "property": "sajulens.kr",
    "period": "2026-09-11~12-10",
    "clicks": 21,
    "impressions": 162,
    "ctr": "13%",
    "avgPosition": 28.7,
    "indexed": 27,
    "notIndexed": 34,
    "indexUpdated": "2026-12-07",
}

# pickmind
s = sites["pickmind"]
s["ms"] = 1299
s["searchConsole"] = {
    "registered": True,
    "property": "pickmind.kr",
    "period": "2026-09-11~12-10",
    "clicks": 40,
    "impressions": 105,
    "ctr": "38.1%",
    "avgPosition": 22.9,
    "indexed": 6,
    "notIndexed": 2,
    "indexUpdated": "2026-12-07",
}

# ---------------------------------------------------------------- daycare
daycare = data["daycare"]
daycare["checkedAt"] = "2026-12-12 11:30"
daycare["comparedTo"] = "2026-12-11"
daycare["summary"]["waitingTotal"] = 624
daycare["summary"]["note"] = (
    "0세반 정원에 여유가 있는 곳 6곳: 행복한(5자리, 단 전체 16/16 만실), 길동새순(3), "
    "구립둔촌·이루니키즈(각 2), 엔젤·구립둔촌푸르지오(각 1). 11곳 대기 합계는 624명(전일 627명)."
)
waiting = {
    "엔젤어린이집": (31, -1),
    "구립둔촌어린이집": (207, -2),
    "사랑어린이집": (83, 1),
    "행복한어린이집": (14, 0),
    "예맘어린이집": (44, -1),
    "구립둔촌푸르지오어린이집": (87, 1),
    "길동새순어린이집": (16, 0),
    "구립길동어린이집": (59, -1),
    "이루니키즈어린이집": (82, 0),
    "아기랑놀이랑어린이집": (0, 0),
    "이큐어린이집": (1, 0),
}
for center in daycare["centers"]:
    if center["name"] in waiting:
        w, ch = waiting[center["name"]]
        center["total"]["waiting"] = w
        center["total"]["change"] = ch
daycare["note"] = (
    "12-12 11:30 점검(토요일)은 12-13 08:00 현재 오늘(12-13) 회차가 아직 실행 전이라 그대로 두었습니다. "
    "11곳 모두 현원 변동이 없어 0세반 정보공시 수치도 그대로이고, 변동은 대기 인원뿐입니다"
    "(구립둔촌 ▼2, 엔젤 ▼1, 예맘 ▼1, 구립길동 ▼1 / 사랑 ▲1, 구립둔촌푸르지오 ▲1). "
    "행복한어린이집은 전체 16/16 만실 유지(0세반은 15/10). 대기 인원은 전체 연령 합산이며, 괄호 값은 12-11 대비 증감입니다."
)

# ---------------------------------------------------------------- naver
naver = data["naver"]
naver["nextCheck"] = "12-13 19:00 회차 예정 — 보안 확인이 남아 있으면 다시 조회하지 못합니다"
naver["note"] = (
    "포인트 기준: 구매 3,000원 이상은 텍스트 리뷰 50원, 사진·동영상 리뷰 150원. "
    "3,000원 미만 주문은 적립 안내가 없습니다. 12-12 19:00 점검에서도 보안 확인 대기로 조회하지 못했습니다."
)
naver["blocked"] = {
    "since": "2026-12-04",
    "days": 10,
    "message": (
        "네이버 로그인 세션이 풀린 뒤 뜬 '영수증 보안 확인' 화면이 완료되지 않아 12-04부터 10일째 "
        "주문·리뷰 조회를 못 하고 있습니다. 앞서 열어 둔 확인 창에서 정답 입력만 마치면 밀린 내역을 바로 이어서 확인합니다."
    ),
}

# ---------------------------------------------------------------- health
health = data["health"]
health["date"] = "2026-12-13"
health["dateLabel"] = "2026년 12월 13일 (일)"
health["weather"] = {
    "place": "서울 강동구",
    "low": "2℃",
    "high": "7℃",
    "apparent": "3℃ (07시)",
    "precip": "낮 0% · 자정 이후 이슬비 40%",
    "sunrise": "07:36",
    "sunset": "17:13",
    "summary": "아침 2℃ → 낮 7℃, 하루 종일 흐림",
    "dust": {
        "level": "좋음",
        "pm10": 23,
        "pm25": 19,
        "measuredAt": "07시 강동구 측정소",
        "outlook": "PM10 23·PM2.5 19㎍/㎥ — PM10 24시간 등급 '좋음', PM2.5 '보통'.",
    },
    "advice": (
        "어제(-1℃)보다 덜 춥고 낮 강수확률 0%라 오후 걷기가 좋습니다. "
        "미세먼지는 PM10 '좋음'·PM2.5 '보통'으로 8,000보에 무리 없고, 자정 이후 약한 이슬비(40%)가 예보돼 있습니다."
    ),
}
health["course"] = {
    "name": "경복궁 담장길·청와대 앞길·서촌 순환",
    "subtitle": "광화문역 9번 출구 → 광화문광장 → 삼청로(경복궁 동측 담장) → 팔판동 → 청와대로(북측 담장) → 효자동삼거리 → 통인시장 → 서촌 → 광화문역",
    "steps": 8000,
    "distance": "약 5.6km · 도보 약 87분 (삼청공원 왕복 추가 시 약 7.4km)",
    "open": "24시간 개방(궁 담장 밖 공공 보행로) · 입장료 없음 · 일요일 정상",
    "access": "5호선 둔촌동역 → 광화문역 직통 33~38분(환승 없음) · 9번 출구",
    "highlights": [
        "경복궁 동측 담장 삼청로 → 청와대 앞길 → 서촌을 잇는 도심 궁궐 담장길 — 담장 밖 공공 보행로라 입장료 없이 24시간 걸을 수 있습니다.",
        "삼청동·팔판동 골목과 통인시장을 지나 서촌까지 이어져 중간에 쉬거나 먹을 곳이 많습니다.",
        "평지 위주 도심 코스라 겨울에도 걷기 편하지만, 아침 2℃로 노면이 얼 수 있어 오후가 안전합니다.",
        "더 걸으시려면 삼청공원 왕복 +1.8km를 붙이면 약 7.4km가 됩니다.",
        "오늘은 낮 강수확률 0%·미세먼지 '좋음~보통'이라 걷기 무리 없고, 자정 이후에야 약한 이슬비(40%) 예보입니다.",
    ],
    "mapUrl": "https://www.google.com/maps/dir/?api=1&origin=%EA%B4%91%ED%99%94%EB%AC%B8%EC%97%AD&destination=%EA%B4%91%ED%99%94%EB%AC%B8%EC%97%AD&waypoints=%EC%82%BC%EC%B2%AD%EB%8F%99%7C%ED%8C%94%ED%8C%90%EB%8F%99%7C%ED%9A%A8%EC%9E%90%EB%8F%99%EC%82%BC%EA%B1%B0%EB%A6%AC%7C%ED%86%B5%EC%9D%B8%EC%8B%9C%EC%9E%A5&travelmode=walking",
    "badge": "오늘 낮 추천",
}
health["indoor"]["reason"] = "비가 오거나 미세먼지가 나쁠 때 쓸 실내 대안입니다(오늘 낮 강수 0%·미세먼지 '좋음~보통')."
health["indoor"]["advice"] = "오늘은 실외 코스로 충분합니다. 자정 이후 이슬비 예보는 낮 산책에 영향이 없습니다."
health["note"] = "날씨·대기질은 2026-12-13 07:37 재조회 기준입니다(아침 브리핑은 06:23). 날씨 Apple Weather, 대기질 AirKorea 07시 관측."

# ---------------------------------------------------------------- schedule
data["schedule"]["date"] = "2026-12-13"
items = {i["time"]: i for i in data["schedule"]["items"]}
items["06:23"]["detail"] = "날씨·대기질·오늘 일정·8천보 코스(경복궁 담장길) 브리핑"
items["06:23"]["today"] = "done"
items["06:23"]["todayLabel"] = "오늘 완료"
items["06:23"]["tone"] = "green"
items["06:23"]["lastRun"] = "2026-12-13 06:23"

items["07:00"]["detail"] = "SEO 글 1건 공개 발행(58호 · 네이버-두나무 기업결합 심사)"
items["07:00"]["today"] = "done"
items["07:00"]["todayLabel"] = "오늘 완료"
items["07:00"]["tone"] = "green"
items["07:00"]["lastRun"] = "2026-12-13 07:10"

items["07:30"]["detail"] = "사이트 5곳·블로그·어린이집·날씨 최신화 후 GitHub Pages 배포"
items["07:30"]["today"] = "done"
items["07:30"]["todayLabel"] = "오늘 완료"
items["07:30"]["tone"] = "green"
items["07:30"]["lastRun"] = "2026-12-13 08:12"

items["11:30"]["today"] = "upcoming"
items["11:30"]["todayLabel"] = "11:30 예정"
items["11:30"]["tone"] = "cyan"
items["11:30"]["lastRun"] = "2026-12-12 11:30"

items["19:00"]["today"] = "blocked"
items["19:00"]["todayLabel"] = "조회 차단"
items["19:00"]["tone"] = "amber"
items["19:00"]["lastRun"] = "2026-12-12 19:00"

items["22:30"]["today"] = "upcoming"
items["22:30"]["todayLabel"] = "22:30 예정"
items["22:30"]["tone"] = "cyan"
items["22:30"]["lastRun"] = "2026-12-12 22:32"

# ---------------------------------------------------------------- tasks
tasks = {t["id"]: t for t in data["tasks"]}

tasks["sajulens-fortune"].update(
    {
        "title": "sajulens 정기 크론 누락·지연",
        "tone": "amber",
        "status": "확인 필요",
        "detail": (
            "오늘 00:15 정기 크론이 돌지 않아 12-12(토) 운세로 멈춰 있던 것을 06:27 수동 재빌드로 12-13(일) 신유일까지 복구했습니다. "
            "최근 실행이 12-10 14:39·12-11 16:35·12-12 16:38(KST)로 7~16시간씩 늦게 도는 패턴입니다. "
            "아침 누락 시 자동 재빌드 점검을 붙일지 정하시면 그대로 세팅하겠습니다."
        ),
    }
)

tasks["naver-security"].update(
    {
        "title": "네이버 영수증 보안 확인",
        "tone": "red",
        "status": "필요",
        "detail": (
            "12-04에 올려 둔 확인 창이 끝나지 않아 19:00 주문·리뷰 점검이 10일째 멈춰 있습니다. "
            "정답 입력만 마치면 밀린 내역을 바로 확인합니다."
        ),
    }
)

tasks["adsense-review"].update(
    {
        "title": "AdSense 승인 거절 — Low value content",
        "tone": "amber",
        "status": "결정 필요",
        "detail": (
            "tokenpilot.tistory.com이 신청 25일 만인 12-12 19:04에 'Needs attention · Low value content'로 바뀌었습니다"
            "(그전까지 Getting ready). 글은 58건으로 쌓였지만 색인 59건·28일 노출 276회로 검색 유입이 적은 점이 사유로 보입니다. "
            "재심사 요청은 성학 님 이름으로 나가는 일이라 누르지 않았습니다."
        ),
    }
)

tasks["pickmind-ads"].update(
    {
        "detail": (
            "pickmind.kr·onulmaumtarot.kr·sajulens.kr·babyready.kr·tokenpilot.tistory.com 5곳이 "
            "'Needs attention · Low value content'(AdS.txt Not found/Not applicable)이고, "
            "naejipmaryeon.tistory.com만 'Getting ready'입니다."
        ),
    }
)

# ---------------------------------------------------------------- links / footer
for link in data["links"]:
    if link["label"] == "장안벚꽃길":
        link["label"] = "경복궁 담장길"
        link["sub"] = "오늘 걷기 코스 · 구글 지도 경로"
        link["url"] = health["course"]["mapUrl"]

data["footer"]["nextUpdates"] = [
    {"time": "오늘 11:30", "label": "어린이집 대기 현황 점검"},
    {"time": "오늘 19:00", "label": "네이버 주문·리뷰 점검(조회 차단)"},
    {"time": "오늘 22:30", "label": "손목닥터9988 포인트 알림"},
    {"time": "내일 06:23", "label": "아침 브리핑"},
    {"time": "내일 07:00", "label": "티스토리 블로그 자동 발행"},
]

SRC.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("dashboard.json 갱신 완료")
print("  kpis:", [f'{k["label"]}={k["value"]}' for k in data["kpis"]])
print("  sites:", [(s["host"], s["status"], s["ms"]) for s in websites["sites"]])
print("  daycare waiting:", sum(c["total"]["waiting"] for c in daycare["centers"]))
