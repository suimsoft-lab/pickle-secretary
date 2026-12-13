#!/usr/bin/env python3
"""2026-12-14 일일 갱신 패치.

dashboard.json 을 12-14 점검 결과로 갱신합니다.
- 5개 운영 사이트 HTTP·최신 콘텐츠·GitHub 배포 상태 (sajulens 오늘의 운세 미반영 기록)
- Search Console(속성별 3개월/28일)·GA4(28일·7일)·AdSense 상태
- 티스토리 누적 60건(/63) 및 AdSense 재심사 대기(Getting ready · Review requested)
- 어린이집 12-13 최신 수치, 오늘(12-14) 날씨·걷기 코스(국립서울현충원)·일정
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
        "updatedAt": "2026-12-14T08:25:00+09:00",
        "updatedDateLabel": "2026년 12월 14일 (월)",
        "updatedTimeLabel": "08:25",
        "sourceNote": "2026-12-14 07:36~08:20 직접 점검 — 티스토리 60건 · 운영 사이트 5곳(구글 검색·GA4·애드센스 포함) · 어린이집 11곳(12-13 수치)",
    }
)

# ---------------------------------------------------------------- kpis
kpi = {k["id"]: k for k in data["kpis"]}
kpi["blog"]["value"] = "60"
kpi["blog"]["sub"] = "색인 59건 · 노출 277회 · 방문 185명"
kpi["sites"]["sub"] = "5곳 모두 200 정상 · 사주 운세 12-13자 그대로"
kpi["daycare"]["sub"] = "명일로 9곳 · 진황도로 2곳 · 대기 625명"
kpi["naver"]["sub"] = "12-03 확인 기준 · 조회 11일 차단"
kpi["schedule"]["sub"] = "06:23 브리핑 · 07:11 발행 · 22:30 손목닥터"

# ---------------------------------------------------------------- blog
blog = data["blog"]
blog["totalPosts"] = 60
blog["latest"] = {
    "date": "2026-12-14T07:11:04+09:00",
    "dateLabel": "2026.12.14 07:11",
    "title": "비트코인 9주 연속 하락 끊나…주간 종가 4만6,400달러·이번 주 PPI와 3대 중앙은행 일정",
    "url": "https://tokenpilot.tistory.com/63",
    "category": "코인 뉴스",
    "series": "정기 실행",
    "verified": "RSS 제목·발행 시각(07:11:04)과 공개 페이지 일치 확인",
}

stats = {s["label"]: s for s in blog["stats"]}
stats["누적 발행"]["value"] = "60"
stats["누적 발행"]["hint"] = "2026-12-14 07:11 기준 · 오늘 1건"
stats["색인된 페이지"]["hint"] = "미색인 14건 · 12-07 보고서 기준(12-14 재확인 동일)"
stats["검색 노출"]["value"] = "277"
stats["검색 노출"]["hint"] = "최근 28일(11/16~12/11) · 클릭 1 · CTR 0.4%"
stats["평균 순위"]["value"] = "14.2"
stats["평균 순위"]["hint"] = "최근 28일 (12-13과 동일)"
stats["GA4 활성 사용자"]["value"] = "185"
stats["GA4 활성 사용자"]["hint"] = "최근 28일 · 12-14 08:00 기준"

blog["indexing"]["note"] = (
    "12-07 보고서의 색인 59건·미색인 14건이 12-14 조회에서도 그대로입니다. "
    "미색인 사유는 대체 페이지(정규 태그) 5·발견됨-색인 안 됨 5·robots.txt 차단 2·기타 4xx 1·크롤링됨-색인 안 됨 1입니다."
)

blog["searchConsole"] = {
    "period": "최근 28일 (2026-11-16 ~ 12-11 데이터)",
    "clicks": 1,
    "impressions": 277,
    "ctr": "0.4%",
    "avgPosition": 14.2,
    "topQueries": blog["searchConsole"].get("topQueries", []),
    "note": (
        "12-14 07:40 조회: 28일 노출 277·클릭 1·평균 14.2위로 12-13(276·14.2위)에서 노출 1회 늘었습니다. "
        "데이터는 12/11까지이고 상위 검색어 15개는 종전과 같습니다."
    ),
}

blog["ga4"] = {
    "property": "EZInvestDaily",
    "last28": {"activeUsers": 185, "views": 425, "sessions": None, "organic": None, "direct": None},
    "last7": {"activeUsers": 71, "views": 119, "sessions": None, "organic": None, "direct": None},
    "note": (
        "12-14 07:20·08:00 GA4 정상 로딩(진입 시 'Missing permissions'로 되돌아가 속성 선택기에서 다시 고른 뒤 열렸습니다). "
        "최근 28일 활성 185명·조회 425회(12-13 172·407), 최근 7일 활성 71명·조회 119회입니다. "
        "7일 세션은 Direct 55·Organic Search 29(+45%)·Organic Social 6·Referral 5·Unassigned 1이고, 조회 상위는 홈 12·/50 10·/48 7·/52 6입니다. "
        "GA4–Search Console 연결 카드는 여전히 미연결입니다."
    ),
}

blog["adsense"] = {
    "site": "tokenpilot.tistory.com",
    "status": "Getting ready · Review requested",
    "result": "Low value content 미승인 후 12-13 09:28 재심사 요청 — 결과 대기",
    "days": 1,
    "since": "2026-12-13",
    "adsTxt": "Not applicable",
    "updated": "2026-12-13 09:28",
    "note": (
        "12-12 19:04 'Needs attention · Low value content'를 확인한 뒤 12-13 09:28 성학 님 지시로 고정 페이지·공지를 보강하고 "
        "재심사를 요청해 'Getting ready'로 돌아갔습니다. 12-14 07:50 재확인에도 상태·상세(Review requested ✓·Verify site ownership ✓)와 "
        "마지막 업데이트 시각(12-13 09:28)이 그대로이고 결과는 아직 나오지 않았습니다(1일 경과, 이전 신청은 25일 소요). "
        "다른 사이트 5곳은 손대지 않았고 상태 변동이 없습니다."
    ),
    "others": [
        {"site": "pickmind.kr", "status": "Needs attention · Low value content", "adsTxt": "Not found", "change": "11-24 이후 동일"},
        {"site": "onulmaumtarot.kr", "status": "Needs attention · Low value content", "adsTxt": "Not found", "change": "11-15 이후 동일"},
        {"site": "sajulens.kr", "status": "Needs attention · Low value content", "adsTxt": "Not found", "change": "11-04 이후 동일"},
        {"site": "babyready.kr", "status": "Needs attention · Low value content", "adsTxt": "Not found", "change": "12-03 이후 동일"},
        {"site": "naejipmaryeon.tistory.com", "status": "Getting ready", "adsTxt": "Not applicable", "change": "12-02 이후 동일"},
    ],
}

blog["recentPosts"] = [
    {"date": "2026.12.14", "title": "비트코인 9주 연속 하락 끊나…주간 종가 4만6,400달러·이번 주 PPI와 3대 중앙은행 일정", "url": "https://tokenpilot.tistory.com/63", "category": "코인 뉴스", "source": "정기 실행"},
    {"date": "2026.12.13", "title": "마이크론 실적발표 한국시간 12월 18일 오전 6시 30분: 1분기 예상치·가이던스·옵션 변동폭 정리", "url": "https://tokenpilot.tistory.com/59", "category": "미국 주식", "source": "12-13 08:17 별도 작업"},
    {"date": "2026.12.13", "title": "네이버 두나무 합병, 12월 16일 공정위 전원회의…'거래소 지분 20%'와 남은 3관문", "url": "https://tokenpilot.tistory.com/58", "category": "가상자산 정책·세금", "source": "정기 실행"},
    {"date": "2026.12.12", "title": "오라클 실적발표 한국시간 12월 15일 오전 7시: 2분기 예상치·RPO·시나리오 정리", "url": "https://tokenpilot.tistory.com/57", "category": "미국 주식", "source": "12-12 08:15 별도 작업"},
    {"date": "2026.12.12", "title": "업비트 신규 상장 코인 왜 급락하나…'상장빔' 뒤 30일 -33% '설거지' 구조와 확인할 4가지", "url": "https://tokenpilot.tistory.com/56", "category": "코인 뉴스", "source": "정기 실행"},
    {"date": "2026.12.11", "title": "연준 금리 인상 4.00~4.25%와 11월 CPI 3.7%: 점도표·증시 급락 정리", "url": "https://tokenpilot.tistory.com/55", "category": "미국 주식", "source": "12-11 08:14 별도 작업"},
]

blog["notices"] = [
    "Search Console·GA4·AdSense 수치는 2026-12-14 07:40~08:05에 Google 계정으로 직접 확인했습니다. 노출·클릭·평균 순위는 최근 28일(11/16~12/11) 값이고, 색인 수치는 12/7 갱신 보고서 기준입니다.",
    "AdSense: tokenpilot.tistory.com은 12-13 09:28 재심사 요청 후 'Getting ready(Review requested)'가 유지되고 있고 결과는 아직 없습니다. 같은 계정 사이트 6곳 중 승인(Ready)된 곳은 아직 없습니다.",
    "GA4: 티스토리 28일 활성 185명·조회 425회(7일 71명·119회), onulmaumtarot.kr 28일 활성 402명·조회 약 1,300회(7일 100명·304회)입니다. sajulens.kr·pickmind.kr·amirer21.github.io·eu-spoon.vercel.app은 이 계정에 GA4 속성이 없습니다.",
    "Search Console은 onulmaumtarot.kr·sajulens.kr·pickmind.kr 3곳만 소유권이 확인돼 있고, amirer21.github.io는 속성은 있으나 소유권 미인증(12-14 재확인), eu-spoon.vercel.app은 속성이 없습니다.",
    "누적 60건은 12-14 07:11 정기 실행이 비트코인 주간 종가·이번 주 일정 글(/63)을 공개 발행한 결과입니다. 12-13 08:17에 올라온 마이크론 실적 프리뷰(/59)도 함께 반영했습니다.",
    "sajulens.kr/fortune/daily/는 12-14 08:10 현재에도 '2026년 12월 13일 (일)' 운세가 노출되고 있습니다. 오늘(12-14) 자 재빌드는 아직 실행되지 않았습니다(최근 실행 12-13 14:55, 정기 크론 00:15 KST가 수 시간~십수 시간 늦게 도는 상태).",
]

# ---------------------------------------------------------------- websites
websites = blog["websites"]
websites["checkedAt"] = "2026-12-14 07:38"
websites["summary"] = {"total": 5, "online": 5, "avgMs": 429}
websites["note"] = (
    "접속 상태·응답 속도는 2026-12-14 07:38 KST에 직접 조회한 값이고(리다이렉트 포함·1회 측정), "
    "Google 검색(Search Console)·방문(GA수)·애드센스 상태도 같은 날 07:40~08:05에 Google 계정으로 직접 확인했습니다. "
    "노출·클릭·평균 순위는 최근 3개월(티스토리는 11/16~12/11인 28일) 값이고, 색인 수치는 12/7 갱신 보고서 기준입니다. "
    "5곳 모두 HTTP 200으로 응답했으나 sajulens.kr의 오늘의 운세는 12-13(일) 자로 남아 있습니다."
).replace("GA수", "GA4")

sites = {s["id"]: s for s in websites["sites"]}

# amirer21
s = sites["amirer21"]
s["status"] = 200
s["ms"] = 282
s["content"] = {
    "label": "최신 글",
    "title": "Gemini Transcribe 1 사용 가이드: 회의록·자막용 전사와 실시간 음성 인식 선택 기준",
    "meta": "2026-12-13 08:36 발행(#186)",
    "url": "https://amirer21.github.io/ko/2026/ai/gemini-transcribe-1-meeting-caption-guide/",
}
s["github"] = {
    "push": "2026-12-13 08:36",
    "commit": "docs: add Gemini Transcribe 1 meeting and caption guide (#186)",
    "ci": "Pages 배포 성공",
    "ciTone": "green",
    "ciAt": "2026-12-13 08:36",
}
s["searchConsole"] = {
    "registered": False,
    "status": "미등록",
    "note": "속성은 있으나 소유권 미인증(12-14 재확인 — 접근 권한 없음)",
}
s["analytics"] = {"status": "미연결", "note": "이 계정에 GA4 속성 없음"}
s["adsense"] = {"registered": False, "status": "미등록", "note": "AdSense 미등록"}

# eu-spoon
s = sites["euspoon"]
s["status"] = 200
s["ms"] = 209
s["content"] = {
    "label": "화면",
    "title": "비회원 시작 화면·아기 정보 입력까지 정상 렌더링 (이유식 식단·기록)",
    "meta": "2026-12-14 08:08 확인 · 마지막 배포 12-13 00:37",
    "url": "https://eu-spoon.vercel.app/",
}
s["github"] = {
    "push": "2026-12-13 00:37",
    "commit": "feat: add ingredient cube preparation guides and release notes",
    "ci": "Vercel 자동 배포",
    "ciTone": "slate",
    "ciAt": None,
}
s["searchConsole"] = {"registered": False, "status": "미등록", "note": "속성 없음"}
s["analytics"] = {"status": "미연결", "note": "GA4 속성 없음"}
s["adsense"] = {"registered": False, "status": "미등록", "note": "AdSense 미등록"}

# tarot
s = sites["tarot"]
s["status"] = 200
s["ms"] = 619
s["content"] = {
    "label": "콘텐츠",
    "title": "2026 연말·겨울 특집 3종(결산·신년 목표·관계 정리) 노출",
    "meta": "마지막 배포 11-17 21:55",
    "url": "https://www.onulmaumtarot.kr/",
}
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
    "period": "2026-09-12~12-11",
    "clicks": 153,
    "impressions": 3507,
    "ctr": "4.4%",
    "avgPosition": 11.8,
    "indexed": 136,
    "notIndexed": 91,
    "indexUpdated": "2026-12-07",
}
s["analytics"] = {
    "status": "ok",
    "property": "maum-tarot",
    "activeUsers28d": 402,
    "activeUsers7d": 100,
    "views28d": 1300,
    "views7d": 304,
    "views28dShort": True,
}
s["adsense"] = {
    "registered": True,
    "status": "Needs attention",
    "detail": "Low value content",
    "adsTxt": "Not found",
    "updated": "2026-11-15",
}

# sajulens
s = sites["sajulens"]
s["status"] = 200
s["ms"] = 352
s["content"] = {
    "label": "운세",
    "title": "띠별 오늘의 운세가 12월 13일 (일) 자로 남아 있음 — 오늘(12-14 월) 미반영",
    "meta": "08:10 확인 · 오늘 자 재빌드 미실행(최근 실행 12-13 14:55)",
    "url": "https://sajulens.kr/fortune/daily/",
}
s["github"] = {
    "push": "2026-11-17 21:54",
    "commit": "feat: place Coupang banner below free fortune submit button",
    "ci": "12-13 14:55 정기 실행 성공 · 오늘(12-14) 실행 없음",
    "ciTone": "amber",
    "ciAt": "2026-12-13 14:55",
}
s["searchConsole"] = {
    "registered": True,
    "property": "sajulens.kr",
    "period": "2026-09-12~12-11",
    "clicks": 21,
    "impressions": 165,
    "ctr": "12.7%",
    "avgPosition": 28.2,
    "indexed": 27,
    "notIndexed": 34,
    "indexUpdated": "2026-12-07",
}
s["analytics"] = {"status": "미연결", "note": "웹 GA4 속성 없음(앱 속성만)"}
s["adsense"] = {
    "registered": True,
    "status": "Needs attention",
    "detail": "Low value content",
    "adsTxt": "Not found",
    "updated": "2026-11-04",
}

# pickmind
s = sites["pickmind"]
s["status"] = 200
s["ms"] = 685
s["content"] = {
    "label": "콘텐츠",
    "title": "'2026 한 해 결산 & 나의 마무리 유형' 등 테스트 노출",
    "meta": "마지막 배포 11-09 23:49",
    "url": "https://pickmind.kr/",
}
s["github"] = {
    "push": "2026-11-09 23:49",
    "commit": "Document verified production deployment",
    "ci": "Actions 없음",
    "ciTone": "slate",
    "ciAt": None,
}
s["searchConsole"] = {
    "registered": True,
    "property": "pickmind.kr",
    "period": "2026-09-12~12-11",
    "clicks": 40,
    "impressions": 103,
    "ctr": "38.8%",
    "avgPosition": 22.2,
    "indexed": 6,
    "notIndexed": 2,
    "indexUpdated": "2026-12-07",
}
s["analytics"] = {"status": "미연결", "note": "이 계정에 GA4 속성 없음"}
s["adsense"] = {
    "registered": True,
    "status": "Needs attention",
    "detail": "Low value content",
    "adsTxt": "Not found",
    "updated": "2026-11-24",
}

# ---------------------------------------------------------------- daycare
daycare = data["daycare"]
daycare["checkedAt"] = "2026-12-13 11:30"
daycare["comparedTo"] = "2026-12-12"
daycare["summary"]["waitingTotal"] = 625
daycare["summary"]["note"] = (
    "0세반 정원에 여유가 있는 곳 6곳: 행복한(5자리, 단 전체 16/16 만실), 길동새순(3), "
    "구립둔촌·이루니키즈(각 2), 엔젤·구립둔촌푸르지오(각 1). 11곳 대기 합계는 625명(전일 624명)."
)
waiting = {
    "엔젤어린이집": (33, 2),
    "구립둔촌어린이집": (207, 0),
    "사랑어린이집": (84, 1),
    "행복한어린이집": (13, -1),
    "예맘어린이집": (44, 0),
    "구립둔촌푸르지오어린이집": (87, 0),
    "길동새순어린이집": (16, 0),
    "구립길동어린이집": (58, -1),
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
    "12-13 11:30 점검(일요일)이 마지막 확인분입니다. 12-14 11:30 회차는 08:20 현재 실행 전입니다. "
    "11곳 모두 현원 변동이 없어 0세반 정보공시 수치도 그대로이고, 변동은 대기 인원뿐입니다"
    "(엔젤 ▲2, 사랑 ▲1 / 행복한 ▼1, 구립길동 ▼1). "
    "행복한어린이집은 전체 16/16 만실 유지(0세반은 15/10). 대기 인원은 전체 연령 합산이며, 괄호 값은 12-12 점검 대비 증감입니다."
)

# ---------------------------------------------------------------- naver
naver = data["naver"]
naver["nextCheck"] = "오늘 19:00 회차 — 보안 확인이 남아 있으면 다시 조회하지 못합니다"
naver["note"] = (
    "포인트 기준: 구매 3,000원 이상은 텍스트 리뷰 50원, 사진·동영상 리뷰 150원. "
    "3,000원 미만 주문은 적립 안내가 없습니다. 12-13 19:00 점검에서도 보안 확인 대기로 조회하지 못했습니다."
)
naver["blocked"] = {
    "since": "2026-12-04",
    "days": 11,
    "message": (
        "네이버 로그인 세션이 풀린 뒤 뜬 '영수증 보안 확인' 화면이 완료되지 않아 12-04부터 11일째 "
        "주문·리뷰 조회를 못 하고 있습니다. 앞서 열어 둔 확인 창에서 정답 입력만 마치면 밀린 내역을 바로 이어서 확인합니다."
    ),
}

# ---------------------------------------------------------------- health
health = data["health"]
health["date"] = "2026-12-14"
health["dateLabel"] = "2026년 12월 14일 (월)"
health["weather"] = {
    "place": "서울 강동구",
    "low": "3℃",
    "high": "7℃",
    "apparent": "2℃ (07시)",
    "precip": "낮 0% · 04시 이후 전 시간대 0%",
    "sunrise": "07:37",
    "sunset": "17:13",
    "summary": "아침 5℃ → 낮 7℃, 하루 종일 흐림",
    "dust": {
        "level": "좋음",
        "pm10": 6,
        "pm25": 2,
        "measuredAt": "07시 강동구 측정소",
        "outlook": "PM10 6·PM2.5 2㎍/㎥ — 1시간·24시간 등급 모두 '좋음'.",
    },
    "advice": (
        "아침 5℃(체감 2℃)로 어제보다 덜 춥고 낮 강수확률 0%라 오후 걷기 좋습니다. "
        "미세먼지는 PM10·PM2.5 모두 '좋음'으로 8,000보에 무리 없습니다. 오후 바람 최대 18km/h, 일몰 17:13입니다."
    ),
}
health["course"] = {
    "name": "국립서울현충원 숲길 순환",
    "subtitle": "동작역 → 정문 → 현충탑·현충문 → 겨레얼마당 은행나무길 → 현충지(연못) → 솔내길 → 아람길 → 호국지장사 → 장군묘역 → 동문/정문",
    "steps": 8000,
    "distance": "약 5.5~6km(실측 구간 합산 추정) · 도보 1시간 20분~1시간 40분",
    "open": "매일 06:00~18:00 (정문·동문·통문 5개소, 연중무휴) · 입장료·주차 무료 · 월요일 휴관 없음",
    "access": "중앙보훈병원역(9호선 급행) → 동작역 8정거장 28분 → 5·8번 출구 → 도보 5분(308m) · 댁에서 총 45분",
    "highlights": [
        "현충탑·현충문에서 시작해 겨레얼마당 은행나무길, 현충지 연못, 차량 통제 숲길 '솔내길'(전망대)과 아람길로 이어지는 평지 위주 순환 코스입니다.",
        "동작역 8번 출구→현충탑 0.6km/10분, 동작역→호국지장사 1.9km/35분, 동작역→상도출입문 2.4km/45분 실측 구간을 잇는 순환으로 약 5.5~6km·8,000보 내외입니다(공식 코스 거리 표기는 없음).",
        "오늘은 흐림·낮 강수 0%·미세먼지 '좋음'이라 걷기 무리 없습니다. 다만 참배 공간이라 큰 소리·반려동물·자전거/킥보드 통행이 금지됩니다.",
        "폐문이 18:00, 일몰이 17:13이라 오후 3시 이전 입장이 여유롭습니다. 그늘이 추우니 바람막이를 챙기세요.",
        "호국전시관·유품전시관은 09:30~17:30(마지막 입장 17:00, 무료)으로 오늘 월요일은 관람 가능합니다.",
    ],
    "mapUrl": "https://maps.google.com/?cid=12208586948369296920",
    "badge": "오늘 추천",
}
health["indoor"] = {
    "name": "현충원 호국전시관·유품전시관",
    "hours": "09:30 ~ 17:30 (마지막 입장 17:00) · 무료",
    "access": "현충원 경내 · 동작역에서 도보 약 10분(현충탑 0.6km)",
    "reason": "날씨가 흐려지거나 추울 때 같은 구역에서 쓸 수 있는 실내 대안입니다(오늘 낮 강수 0%·미세먼지 '좋음').",
    "badge": "실내 대안",
    "advice": "오늘은 실외 순환으로 충분합니다. 12~2월에는 이 두 전시관만 토·공휴일 휴관이라 평일인 오늘은 정상 관람됩니다.",
}
health["note"] = (
    "날씨·대기질은 2026-12-14 07:39 재조회 기준입니다(아침 브리핑은 06:23). 날씨 Apple Weather, "
    "대기질 AirKorea 07시 관측·강동구 측정소. 현충원 개방·전시관 시간은 공식 안내(국가보훈부)로 확인했습니다."
)

# ---------------------------------------------------------------- schedule
data["schedule"]["date"] = "2026-12-14"
items = {i["time"]: i for i in data["schedule"]["items"]}
items["06:23"]["detail"] = "날씨·대기질·오늘 일정·8천보 코스(국립서울현충원) 브리핑"
items["06:23"]["today"] = "done"
items["06:23"]["todayLabel"] = "오늘 완료"
items["06:23"]["tone"] = "green"
items["06:23"]["lastRun"] = "2026-12-14 06:23"

items["07:00"]["detail"] = "SEO 글 1건 공개 발행(60호 · 비트코인 주간 종가·이번 주 일정)"
items["07:00"]["today"] = "done"
items["07:00"]["todayLabel"] = "오늘 완료"
items["07:00"]["tone"] = "green"
items["07:00"]["lastRun"] = "2026-12-14 07:11"

items["07:30"]["detail"] = "사이트 5곳·블로그·어린이집·날씨 최신화 후 GitHub Pages 배포"
items["07:30"]["today"] = "done"
items["07:30"]["todayLabel"] = "오늘 완료"
items["07:30"]["tone"] = "green"
items["07:30"]["lastRun"] = "2026-12-14 08:25"

items["11:30"]["today"] = "upcoming"
items["11:30"]["todayLabel"] = "11:30 예정"
items["11:30"]["tone"] = "cyan"
items["11:30"]["lastRun"] = "2026-12-13 11:30"

items["19:00"]["today"] = "blocked"
items["19:00"]["todayLabel"] = "조회 차단"
items["19:00"]["tone"] = "amber"
items["19:00"]["lastRun"] = "2026-12-13 19:00"

items["22:30"]["today"] = "upcoming"
items["22:30"]["todayLabel"] = "22:30 예정"
items["22:30"]["tone"] = "cyan"
items["22:30"]["lastRun"] = "2026-12-13 22:30"

# ---------------------------------------------------------------- tasks
tasks = {t["id"]: t for t in data["tasks"]}

tasks["sajulens-fortune"].update(
    {
        "title": "sajulens 오늘의 운세 미반영",
        "tone": "amber",
        "status": "확인 필요",
        "detail": (
            "12-14 08:10 현재 /fortune/daily/에 12-13(일) 운세가 그대로 노출됩니다. 정기 크론은 00:15 KST 예정이지만 "
            "최근 실행이 12-13 14:55·12-12 16:38·12-11 16:35·12-10 14:39로 7~16시간씩 늦게 돌고 있고, 오늘 실행은 아직 없습니다. "
            "12-13에는 06:27 수동 재빌드로 복구했고, 아침 누락 시 자동 재빌드 점검을 붙일지는 정하시면 그대로 세팅하겠습니다."
        ),
    }
)

tasks["naver-security"].update(
    {
        "detail": (
            "12-04에 올려 둔 확인 창이 끝나지 않아 19:00 주문·리뷰 점검이 11일째 멈춰 있습니다. "
            "정답 입력만 마치면 밀린 내역을 바로 확인합니다."
        ),
    }
)

tasks["adsense-review"].update(
    {
        "title": "AdSense 재심사 결과 대기 — Getting ready",
        "tone": "amber",
        "status": "결과 대기",
        "detail": (
            "12-12 19:04 'Low value content' 미승인 확인 → 12-13 09:28 고정 페이지·공지 보강 후 재심사 요청. "
            "12-14 08:00 재확인에도 'Getting ready · Review requested'가 유지되고 결과는 없습니다(1일 경과, 이전 신청은 25일 소요). "
            "결과가 나오면 상태·Status details로 확인해 보고하겠습니다."
        ),
    }
)

tasks["amirer-sc"].update(
    {
        "detail": "속성은 만들어져 있지만 12-14 재확인에도 접근 권한이 없어 검색 성과가 잡히지 않습니다(HTML 파일 인증 방식).",
    }
)

tasks["pickmind-ads"].update(
    {
        "detail": (
            "pickmind.kr·onulmaumtarot.kr·sajulens.kr·babyready.kr·tokenpilot.tistory.com 5곳이 "
            "'Needs attention · Low value content'(Ads.txt Not found/Not applicable)이고, "
            "naejipmaryeon.tistory.com만 'Getting ready'입니다. tokenpilot만 재심사 요청으로 'Getting ready'로 돌아갔습니다."
        ),
    }
)

# ---------------------------------------------------------------- links / footer
for link in data["links"]:
    if link["label"] in ("경복궁 담장길", "장안벚꽃길"):
        link["label"] = "국립서울현충원"
        link["sub"] = "오늘 걷기 코스 · 구글 지도"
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
