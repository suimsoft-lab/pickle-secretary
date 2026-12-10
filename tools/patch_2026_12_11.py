#!/usr/bin/env python3
"""2026-12-11(KST) 일일 갱신 — 07:33~07:47 직접 점검분 반영."""
import json
from pathlib import Path

P = Path(__file__).resolve().parent.parent / "data" / "dashboard.json"
d = json.loads(P.read_text(encoding="utf-8"))

# ---------------------------------------------------------------- meta
d["meta"].update({
    "updatedAt": "2026-12-11T07:50:00+09:00",
    "updatedDateLabel": "2026년 12월 11일 (금)",
    "updatedTimeLabel": "07:50",
    "sourceNote": "2026-12-11 07:33~07:47 직접 점검 — 티스토리 54건 · 운영 사이트 5곳(구글 검색·GA4·애드센스 포함) · 어린이집 11곳(12-10 수치)",
})

# ---------------------------------------------------------------- KPIs
kpis = {k["id"]: k for k in d["kpis"]}
kpis["blog"]["value"] = "54"
kpis["blog"]["sub"] = "색인 59건 · 노출 208회 · 방문 151명"
kpis["sites"]["sub"] = "5곳 모두 200 정상 · 사주 운세 미갱신"
kpis["naver"]["sub"] = "12-03 확인 기준 · 조회 7일 차단"
kpis["schedule"]["sub"] = "06:23 ~ 22:30 · 아침 브리핑 재개"

# ---------------------------------------------------------------- blog
b = d["blog"]
b["totalPosts"] = 54
b["latest"] = {
    "date": "2026-12-11T07:14:07+09:00",
    "dateLabel": "2026.12.11 07:14",
    "title": "미국 11월 CPI 3.7%·근원 2.9% 예상 부합…비트코인 4만7천달러 급락, 5만달러 회복 조건 3가지",
    "url": "https://tokenpilot.tistory.com/54",
    "category": "코인 뉴스",
    "chars": 3803,
    "series": "정기 실행",
    "verified": "RSS 제목·발행 시각(07:14:07)과 공개 페이지 일치 확인",
}

st = {s["label"]: s for s in b["stats"]}
st["누적 발행"].update({"value": "54", "hint": "2026-12-11 07:14 기준 · 오늘 1건", "trend": "up"})
st["색인된 페이지"].update({"value": "59", "hint": "미색인 14건 · 12-07 보고서 기준", "trend": "up"})
st["검색 노출"].update({"value": "208", "hint": "최근 3개월(11/16~12/8) · 클릭 1 · CTR 0.5%", "trend": "up"})
st["평균 순위"].update({"value": "15.4", "hint": "최근 3개월 (12-10 15.0위)", "trend": "flat"})
st["GA4 활성 사용자"].update({"value": "151", "hint": "최근 28일 · 12-11 07:25 기준", "trend": "up"})

b["searchConsole"].update({
    "period": "최근 3개월 (2026-11-16 ~ 12-08 데이터)",
    "clicks": 1,
    "impressions": 208,
    "ctr": "0.5%",
    "avgPosition": 15.4,
    "topQueries": [
        {"query": "델 실적발표일", "clicks": 0, "impressions": 24},
        {"query": "델 실적 발표 시간", "clicks": 0, "impressions": 6},
        {"query": "dell 실적 발표 시간", "clicks": 0, "impressions": 5},
        {"query": "델 실적발표 시간", "clicks": 1, "impressions": 4},
        {"query": "dell 실적발표일", "clicks": 0, "impressions": 3},
        {"query": "5월 연휴", "clicks": 0, "impressions": 2},
        {"query": "5월 공휴일", "clicks": 0, "impressions": 2},
        {"query": "한국 5월 공휴일", "clicks": 0, "impressions": 2},
        {"query": "브로드컴 실적발표 한국시간", "clicks": 0, "impressions": 1},
        {"query": "브로드컴 실적발표 시간", "clicks": 0, "impressions": 1},
        {"query": "앤트로픽 비트코인", "clicks": 0, "impressions": 1},
        {"query": "델 실적 발표", "clicks": 0, "impressions": 1},
        {"query": "5월 25일 공휴일", "clicks": 0, "impressions": 1},
    ],
    "note": "12-11 07:35 조회: 노출 194 → 208, 평균 순위 15.0 → 15.4위. 검색어가 11개에서 13개로 늘어 '브로드컴 실적발표 한국시간·시간'이 새로 잡혔습니다(각 노출 1). 클릭 1건은 11-23 델 실적 프리뷰 글 몫입니다. 데이터는 12/8까지입니다.",
})
b["ga4"].update({
    "property": "EZInvestDaily",
    "last28": {"activeUsers": 151, "views": 373, "sessions": None, "organic": None, "direct": None},
    "last7": {"activeUsers": 52, "views": 101, "sessions": None, "organic": None, "direct": None},
    "note": "12-11 07:25 GA4 정상 로딩(5일 멈춤 뒤 첫 정상). 최근 28일 활성 151명·조회 373회, 최근 7일 활성 52명·조회 101회입니다. 7일 세션 채널 Direct 40·Organic Search 25·Referral 8·Organic Social 6이고, 유입원에 suimsoft-lab.github.io(비서실 대시보드) 8세션·t.co 6세션이 잡혔습니다. GA4–Search Console 속성 연결 카드는 여전히 미연결입니다.",
})
b["adsense"].update({
    "days": 24,
    "updated": "2026-12-11 07:25",
    "note": "심사 신청 후 24일째 'Getting ready'이고 Status details는 비어 있습니다. 같은 계정의 다른 사이트(pickmind.kr·onulmaumtarot.kr·sajulens.kr·babyready.kr·naejipmaryeon.tistory.com) 상태도 12-11 07:25 확인분입니다.",
    "others": [
        {"site": "pickmind.kr", "status": "Needs attention · Low value content", "adsTxt": "Not found", "change": "11-24 이후 동일"},
        {"site": "onulmaumtarot.kr", "status": "Needs attention · Low value content", "adsTxt": "Not found", "change": "11-15 이후 동일"},
        {"site": "sajulens.kr", "status": "Needs attention · Low value content", "adsTxt": "Not found", "change": "11-04 이후 동일"},
        {"site": "babyready.kr", "status": "Needs attention · Low value content", "adsTxt": "Not found", "change": "12-03 이후 동일(12-09 'Authorized' 표기에서 되돌아감)"},
        {"site": "naejipmaryeon.tistory.com", "status": "Getting ready", "adsTxt": "Not applicable", "change": "12-02 이후 동일"},
    ],
})

new_post = {
    "date": "2026.12.11",
    "title": "미국 11월 CPI 3.7%·근원 2.9% 예상 부합…비트코인 4만7천달러 급락, 5만달러 회복 조건 3가지",
    "url": "https://tokenpilot.tistory.com/54",
    "category": "코인 뉴스",
    "source": "정기 실행",
}
rp = [p for p in b["recentPosts"] if p.get("url") != new_post["url"]]
b["recentPosts"] = [new_post] + rp[:5]

b["notices"] = [
    "Search Console·GA4·AdSense 수치는 2026-12-11 07:25~07:47에 suimsoft 계정으로 직접 확인했습니다. 티스토리 속성은 11-16 생성이라 성과 기간이 11/16~12/8입니다.",
    "AdSense: tokenpilot.tistory.com은 신청 24일째 'Getting ready', 안내 상세 없음. 같은 계정 사이트 5곳은 'Low value content' 유지입니다.",
    "GA4는 12-11 07:25 정상 로딩됐습니다(티스토리 28일 활성 151명·조회 373회, onulmaumtarot.kr 28일 활성 378명·조회 1,324회). sajulens.kr·pickmind.kr·amirer21.github.io·eu-spoon.vercel.app은 이 계정에 GA4 속성이 없습니다.",
    "Search Console은 onulmaumtarot.kr·sajulens.kr·pickmind.kr 3곳만 소유권이 확인돼 있고, amirer21.github.io는 속성은 있으나 소유권 미인증(12-11 재확인), eu-spoon.vercel.app은 속성이 없습니다.",
    "누적 54건은 12-11 07:00 정기 실행이 CPI 글(/54)을 공개 발행한 결과입니다. 12-11 08시대 별도 미국 주식 글은 아직 올라오지 않았습니다.",
]

# ---------------------------------------------------------------- websites
w = b["websites"]
w["checkedAt"] = "2026-12-11 07:33"
w["summary"] = {"total": 5, "online": 5, "avgMs": 420}
w["note"] = (
    "접속 상태·응답 속도는 2026-12-11 07:33 KST에 직접 조회한 값이고(리다이렉트 포함·1회 측정), "
    "Google 검색(Search Console)·방문(GA4)·애드센스 상태도 같은 날 07:25~07:47에 suimsoft 계정으로 직접 확인했습니다. "
    "노출·클릭·평균 순위는 Search Console 최근 3개월(9/9~12/8, 티스토리는 11/16~12/8) 값이고, 색인 수치는 12/7 갱신 보고서 기준입니다. "
    "방문자 수는 GA4 '활성 사용자' 기준(최근 28일·7일)입니다. sajulens.kr은 페이지는 정상이나 오늘(12/11) 운세가 아직 12/10자입니다."
)

sites = {s["id"]: s for s in w["sites"]}

# amirer21
a = sites["amirer21"]
a.update({"status": 200, "ms": 149})
a["content"].update({
    "label": "최신 글",
    "title": "업무용 Gemini 에이전트 확대: Claude 연동·minis·Workspace 이용 조건",
    "meta": "2026-12-10 08:47 발행",
    "url": "https://amirer21.github.io/ko/2026/ai/gemini-business-agent-minis-workspace-guide/",
})
a["github"] = {
    "push": "2026-12-10 08:47",
    "commit": "docs: add Gemini business agent and minis rollout guide (#183)",
    "ci": "Pages 배포 성공",
    "ciTone": "green",
    "ciAt": "2026-12-10 08:49",
}
a["searchConsole"] = {"registered": False, "status": "미등록", "note": "속성은 있으나 소유권 미인증(12-11 확인)"}

# eu-spoon
e = sites["euspoon"]
e.update({"status": 200, "ms": 218})
e["content"].update({
    "label": "화면",
    "title": "비회원 시작 화면까지 정상 렌더링 (이유식 식단·기록)",
    "meta": "2026-12-11 00:01 Vercel Web Analytics 추가 배포",
    "url": "https://eu-spoon.vercel.app/",
})
e["github"] = {
    "push": "2026-12-11 00:01",
    "commit": "Merge PR #2 · Add Vercel Web Analytics",
    "ci": "Vercel 자동 배포",
    "ciTone": "slate",
    "ciAt": None,
}

# tarot
t = sites["tarot"]
t.update({"status": 200, "ms": 730})
t["analytics"] = {
    "status": "ok",
    "property": "maum-tarot",
    "activeUsers28d": 378,
    "activeUsers7d": 164,
    "views28d": 1324,
    "views7d": 296,
    "views28dShort": False,
}

# sajulens
s = sites["sajulens"]
s.update({"status": 200, "ms": 345})
s["content"].update({
    "label": "운세",
    "title": "띠별 오늘의 운세 2026년 12월 10일 (목) 그대로 — 오늘(12/11) 미갱신",
    "meta": "07:33 확인 · 00:15 예정 재빌드 미실행",
    "url": "https://sajulens.kr/fortune/daily/",
})
s["github"] = {
    "push": "2026-11-17 21:54",
    "commit": "feat: place Coupang banner below free fortune submit button",
    "ci": "12-10 14:39 성공 · 오늘 회차 미실행",
    "ciTone": "amber",
    "ciAt": "2026-12-10 14:39",
}

# pickmind
p = sites["pickmind"]
p.update({"status": 200, "ms": 658})

# ---------------------------------------------------------------- daycare
dc = d["daycare"]
dc["checkedAt"] = "2026-12-10 11:30"
dc["note"] = (
    "12-11 11:30 점검은 07:50 현재 아직 실행 전이라 2026-12-10 11:30 점검 수치를 그대로 두었습니다. "
    "11곳 모두 현원 변동이 없어 0세반 정보공시 수치도 그대로이고, 변동은 대기 인원뿐입니다"
    "(구립둔촌 ▲1, 예맘 ▲1, 구립둔촌푸르지오 ▼1). 행복한어린이집은 전체 16/16 만실 유지(0세반은 15/10). "
    "대기 인원은 전체 연령 합산이며, 괄호 값은 12-09 대비 증감입니다."
)

# ---------------------------------------------------------------- naver
n = d["naver"]
n["lastChecked"] = "2026-12-03 19:01"
n["nextCheck"] = "12-11 19:00 회차 예정 — 보안 확인이 남아 있으면 다시 조회하지 못합니다"
n["blocked"].update({
    "since": "2026-12-04",
    "days": 7,
    "message": "네이버 로그인 세션이 풀린 뒤 뜬 '영수증 보안 확인' 화면이 완료되지 않아 12-04부터 7일째 주문·리뷰 조회를 못 하고 있습니다. 앞서 열어 둔 확인 창에서 정답 입력만 마치면 밀린 내역을 바로 이어서 확인합니다.",
})
n["points"]["note"] = "잔액 100원은 12-03 19:01 마지막 확인 기준입니다. 12-04부터 네이버 영수증 보안 확인이 대기해 새 조회가 없습니다."

# ---------------------------------------------------------------- health
h = d["health"]
h["date"] = "2026-12-11"
h["dateLabel"] = "2026년 12월 11일 (금)"
h["weather"] = {
    "place": "서울 강동구",
    "low": "3℃",
    "high": "8℃",
    "apparent": "4℃ (07시)",
    "precip": "시간별 0% · 일별 요약 55%(이슬비)",
    "sunrise": "07:35",
    "sunset": "17:13",
    "summary": "아침 3℃ → 낮 8℃, 낮부터 구름 조금",
    "dust": {
        "level": "좋음",
        "pm10": 10,
        "pm25": 10,
        "measuredAt": "07시 강동구 측정소",
        "outlook": "PM10 10·PM2.5 10㎍/㎥ — 1시간·24시간 등급 모두 '좋음'",
    },
    "advice": "오늘은 아침 3℃에서 낮 8℃까지 오르고 낮부터 맑아집니다. 오전에는 약한 빗방울 가능성과 살얼음이 있어 09시 이후 출발이 좋고, 미세먼지는 '좋음'이라 8,000보 걷기에 무리 없습니다.",
}
h["course"] = {
    "name": "송파둘레길 3코스 (탄천길)",
    "subtitle": "종합운동장역 4번 출구 → 삼성교 → 잠실유수지공원 400m 전 반환",
    "steps": 8000,
    "distance": "왕복 약 6.2km · 약 1시간 35분 (전체 7.4km는 약 9,500보·1시간 50분)",
    "open": "상시 개방 둔치 산책로 · 별도 입장료 없음",
    "access": "중앙보훈병원역 9호선 급행 3정거장·12분 → 종합운동장역, 댁에서 총 약 30분",
    "highlights": [
        "광평교~삼성교 구간은 자전거 통행 제한(보행 전용)이라 걸어가기 쾌적",
        "생태경관보전지역급 경관 · 전망대 3곳 · 꼬마물떼새·중대백로 등 조류 관찰",
        "평지 제방 둔치길이라 부담 적음 (송파구 문화관광 공식 안내)",
    ],
    "mapUrl": "https://maps.google.com/?cid=17623666948840236525",
    "badge": "오늘 09시 이후 추천",
}
h["indoor"] = {
    "name": "잠실 롯데월드몰",
    "hours": "10:30 ~ 22:00",
    "access": "잠실역 8호선 지하 1층 직결 · 코스 종점(잠실유수지공원)에서 가까움",
    "reason": "비가 오거나 미세먼지가 나쁠 때 쓸 실내 대안입니다(오늘 대기질은 '좋음').",
    "badge": "실내 대안",
    "advice": "오늘은 오후 맑음 예보라 실외 코스로 충분합니다.",
}
h["wrist"] = {
    "time": "22:30",
    "targetSteps": 8000,
    "reward": 100,
    "expiry": "당일 자정 소멸",
    "note": "오늘 22:30 알림이 예정돼 있습니다. 8,000보를 채우셨다면 자정 전에 손목닥터9988에서 100p를 받아 두세요. 자정이 지나면 사라집니다.",
}
h["note"] = "날씨·대기질은 2026-12-11 07:33 조회 기준입니다. 날씨 Apple Weather, 대기질 AirKorea(한국환경공단) 07시 관측."

# ---------------------------------------------------------------- schedule
sch = d["schedule"]
sch["date"] = "2026-12-11"
sch["items"] = [
    {
        "time": "06:23",
        "title": "☀️ 아침 브리핑",
        "detail": "날씨·대기질·오늘 일정·챙길 것 브리핑 (사흘 멈춤 뒤 재개)",
        "today": "done",
        "todayLabel": "오늘 완료",
        "tone": "green",
        "lastRun": "2026-12-11 06:23",
        "action": "☀️ 아침 브리핑",
    },
    {
        "time": "07:00",
        "title": "🪙 티스토리 블로그 자동 발행",
        "detail": "SEO 글 1건 공개 발행(54호 · CPI 글)",
        "today": "done",
        "todayLabel": "오늘 완료",
        "tone": "green",
        "lastRun": "2026-12-11 07:14",
        "action": "🪙 티스토리 암호화폐 블로그 자동 운영",
    },
    {
        "time": "11:30",
        "title": "🏫 어린이집 대기 현황 점검",
        "detail": "명일로·진황도로 11곳 정원·현원·대기·0세반 확인",
        "today": "upcoming",
        "todayLabel": "11:30 예정",
        "tone": "cyan",
        "lastRun": "2026-12-10 11:30",
        "action": "🏫 명일로 어린이집 대기 현황 점검",
    },
    {
        "time": "19:00",
        "title": "🛍️ 네이버 주문·리뷰 점검",
        "detail": "영수증 보안 확인 대기로 12-04부터 조회 못 함",
        "today": "blocked",
        "todayLabel": "조회 차단",
        "tone": "amber",
        "lastRun": "2026-12-03 19:01",
        "action": "🛍️ 네이버 주문 점검",
    },
    {
        "time": "22:30",
        "title": "🏃 손목닥터9988 포인트 알림",
        "detail": "당일 8,000보 100p 자정 소멸 전 수령 알림",
        "today": "upcoming",
        "todayLabel": "22:30 예정",
        "tone": "cyan",
        "lastRun": "2026-12-10 22:34",
        "action": "🏃 손목닥터9988 포인트 적립 알림",
    },
]

# ---------------------------------------------------------------- tasks
d["tasks"] = [
    {
        "id": "sajulens-fortune",
        "title": "sajulens.kr 오늘의 운세 미갱신",
        "tone": "amber",
        "tab": "blog",
        "due": None,
        "status": "확인 필요",
        "detail": "07:33 기준 /fortune/daily/ 제목이 '2026년 12월 10일 (목)' 그대로입니다. 'Daily fortune rebuild'는 12-10 14:39 성공이 마지막이고 오늘(00:15 예정) 회차가 아직 돌지 않았습니다. 최근 실행이 7~14시간씩 지연되는 패턴이라 오늘 늦게 반영될 수 있습니다.",
    },
    {
        "id": "naver-security",
        "title": "네이버 영수증 보안 확인",
        "tone": "red",
        "tab": "naver",
        "due": None,
        "status": "필요",
        "detail": "12-04에 올려 둔 확인 창이 끝나지 않아 19:00 주문·리뷰 점검이 7일째 멈춰 있습니다. 정답 입력만 마치면 밀린 내역을 바로 확인합니다.",
    },
    {
        "id": "child-register",
        "title": "아이사랑 아동 등록 + 희망 어린이집 3곳 선택",
        "tone": "red",
        "tab": "daycare",
        "due": None,
        "status": "필요",
        "detail": "마이룸 등록 아동 0명, 대기 신청 0건. 아동 등록 없이는 입소대기 신청을 넣을 수 없습니다.",
    },
    {
        "id": "review-mega",
        "title": "메가MGC커피 아메리카노 리뷰 2건",
        "tone": "slate",
        "tab": "naver",
        "due": "2026-12-07",
        "status": "기한 지남",
        "detail": "기한(2026-12-07)이 지났고 네이버 조회가 막혀 작성·미작성 여부를 확인하지 못했습니다. 예상 적립은 0원입니다.",
    },
    {
        "id": "ga4-sc",
        "title": "GA4 ↔ Search Console 속성 연결",
        "tone": "slate",
        "tab": "blog",
        "due": None,
        "status": "대기",
        "detail": "GA4 홈의 연결 권장 카드가 계속 노출됩니다(미연결). Admin → Search Console 통합에서 약 1분이면 됩니다.",
    },
    {
        "id": "adsense-review",
        "title": "AdSense 사이트 심사 결과",
        "tone": "blue",
        "tab": "blog",
        "due": None,
        "status": "검토 중",
        "detail": "tokenpilot.tistory.com · 2026-11-17 신청 후 24일째 'Getting ready'입니다.",
    },
    {
        "id": "amirer-sc",
        "title": "amirer21.github.io Search Console 소유권 인증",
        "tone": "slate",
        "tab": "blog",
        "due": None,
        "status": "대기",
        "detail": "속성은 만들어져 있지만 12-11 재확인에도 소유권이 인증되지 않아 검색 성과가 잡히지 않습니다(HTML 파일 인증 방식).",
    },
    {
        "id": "pickmind-ads",
        "title": "사이트 3곳 Ads.txt 'Not found'",
        "tone": "amber",
        "tab": "blog",
        "due": None,
        "status": "확인",
        "detail": "pickmind.kr·onulmaumtarot.kr·sajulens.kr가 'Needs attention · Low value content · Not found'로 11월 이후 그대로입니다.",
    },
]

# ---------------------------------------------------------------- links / footer
for link in d["links"]:
    if link.get("label") == "반포한강공원":
        link.update({"label": "잠실유수지공원", "sub": "오늘 걷기 코스 · 지도", "url": "https://maps.google.com/?cid=17623666948840236525"})

d["footer"]["nextUpdates"] = [
    {"time": "오늘 11:30", "label": "어린이집 대기 현황 점검"},
    {"time": "오늘 19:00", "label": "네이버 주문·리뷰 점검(조회 차단)"},
    {"time": "오늘 22:30", "label": "손목닥터9988 포인트 알림"},
    {"time": "내일 06:23", "label": "아침 브리핑"},
]
d["footer"]["note"] = "이 페이지는 data/dashboard.json 하나만 갱신하면 내용이 바뀌는 정적 대시보드입니다. 매일 07:30 정기 액션이 자동 갱신합니다."

P.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("updated", P)
