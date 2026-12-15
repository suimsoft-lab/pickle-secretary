#!/usr/bin/env python3
"""2026-12-16 일일 갱신 패치.

dashboard.json 을 12-16 직접 점검 결과로 갱신합니다.
- 5개 운영 사이트 HTTP·최신 콘텐츠·GitHub 푸시/배포 상태 (sajulens 오늘의 운세 12-15자 미반영)
- Search Console(속성별 3개월)·GA4(28일·7일)·AdSense 상태
- 티스토리 누적 64건(/67) 및 AdSense 재심사 대기(Getting ready · 3일 경과)
- 어린이집 12-15 최신 수치(622명), 오늘(12-16) 비 4~6℃·걷기 코스(을지로·명동 지하도상가)·일정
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
        "updatedAt": "2026-12-16T07:52:00+09:00",
        "updatedDateLabel": "2026년 12월 16일 (수)",
        "updatedTimeLabel": "07:52",
        "sourceNote": "2026-12-16 07:31~07:50 직접 점검 — 티스토리 64건 · 운영 사이트 5곳(Search Console·AdSense·GA4 모두 조회) · 어린이집 11곳(12-15 수치) · 오늘 비 4~6℃",
    }
)

# ---------------------------------------------------------------- kpis
kpi = {k["id"]: k for k in data["kpis"]}
kpi["blog"]["value"] = "64"
kpi["blog"]["sub"] = "색인 65건 · 노출 296회 · 방문 212명(12-16 확인)"
kpi["sites"]["sub"] = "5곳 모두 200 정상 · 사주 운세 12-15자 그대로"
kpi["daycare"]["sub"] = "명일로 9곳 · 진황도로 2곳 · 대기 622명"
kpi["naver"]["sub"] = "12-03 확인 기준 · 조회 13일 차단"
kpi["schedule"]["sub"] = "06:23 브리핑 · 07:14 발행 · 22:30 손목닥터"

# ---------------------------------------------------------------- blog
blog = data["blog"]
blog["totalPosts"] = 64
blog["latest"] = {
    "date": "2026-12-16T07:14:16+09:00",
    "dateLabel": "2026.12.16 07:14",
    "title": "비트코인 4만5천달러, 근원 PPI 0.4%·달러지수 106이 눌렀다…원·달러 1,344원과 4만달러 지지선",
    "url": "https://tokenpilot.tistory.com/67",
    "category": "코인 뉴스",
    "series": "정기 실행",
    "verified": "RSS 제목·발행 시각(07:14:16)·관리자 글 64건과 공개 페이지 일치 확인",
}

stats = {s["label"]: s for s in blog["stats"]}
stats["누적 발행"]["value"] = "64"
stats["누적 발행"]["hint"] = "2026-12-16 07:14 기준 · 오늘 1건(12-15 별도 1건 포함)"
stats["색인된 페이지"]["value"] = "65"
stats["색인된 페이지"]["hint"] = "미색인 15건 · 12-11 갱신 보고서(12-16 재확인 동일)"
stats["검색 노출"]["value"] = "296"
stats["검색 노출"]["hint"] = "최근 28일(11/16~12/13) · 클릭 1 · CTR 0.3%"
stats["검색 노출"]["trend"] = "up"
stats["평균 순위"]["value"] = "13.7"
stats["평균 순위"]["hint"] = "최근 28일 (12-15 14.2 → 13.7)"
stats["평균 순위"]["trend"] = "up"
stats["GA4 활성 사용자"]["value"] = "212"
stats["GA4 활성 사용자"]["hint"] = "최근 28일 · 07:29 조회(12-15 로딩 실패 뒤 회복)"
stats["GA4 활성 사용자"]["trend"] = "up"

blog["indexing"].update(
    {
        "indexed": 65,
        "notIndexed": 15,
        "reportUpdated": "2026-12-11",
        "note": "12-11 갱신 보고서에서 색인 65건·미색인 15건으로 늘었습니다(12-07 보고서 59·14). 미색인 사유는 대체 페이지(정규 태그) 5·발견됨-색인 안 됨 5·크롤링됨-색인 안 됨 2·robots.txt 차단 2·기타 4xx 1이고, 12-16 07:17 조회에서도 같은 값이었습니다.",
    }
)

sc = blog["searchConsole"]
sc.update(
    {
        "period": "최근 28일 (2026-11-16 ~ 12-13 데이터)",
        "clicks": 1,
        "impressions": 296,
        "ctr": "0.3%",
        "avgPosition": 13.7,
        "note": "12-16 07:17·07:40 조회: 최근 28일 노출 296·클릭 1·CTR 0.3%·평균 13.7위 — 12-15(277·1·14.2)보다 노출 19건 늘고 평균 순위가 0.5단 올랐습니다. 데이터 구간이 12/13까지로 하루 늘었고, 상위 검색어 10개는 종전과 같습니다.",
    }
)

blog["ga4"].update(
    {
        "property": "EZInvestDaily · 12-16 조회",
        "last28": {
            "activeUsers": 212,
            "views": 426,
            "sessions": None,
            "organic": None,
            "direct": None,
        },
        "last7": {
            "activeUsers": 95,
            "views": 139,
            "sessions": None,
            "organic": None,
            "direct": None,
        },
        "note": "12-16 07:17~07:41 GA4가 사흘 연속 'Loading…' 실패 뒤 정상 로딩됐습니다. 최근 28일 활성 212명·이벤트 1.4K·조회 426회(12-14 185·1.3K·425), 최근 7일 활성 95명(+93.9%)·조회 139회(+47.9%). 세션 채널은 Direct 74·Organic Search 34(+47.8%)·Referral 4·Organic Social 4이고, 세션 소스에 google/organic 2건이 처음 잡혔습니다(daum/organic 31·suimsoft-lab.github.io/referral 4·t.co/referral 4). GA4–Search Console 연결 카드는 여전히 미연결입니다.",
        "stale": False,
        "checkedAt": "2026-12-16 07:41",
        "status": "정상",
        "propertyName": "EZInvestDaily",
    }
)

ad = blog["adsense"]
ad.update(
    {
        "status": "Getting ready · Review requested",
        "result": "Low value content 미승인 후 12-13 09:28 재심사 요청 — 결과 대기",
        "days": 3,
        "since": "2026-12-13",
        "adsTxt": "Not applicable",
        "updated": "2026-12-13 09:28",
        "note": "12-12 19:04 'Needs attention · Low value content'를 확인한 뒤 12-13 09:28 성학 님 지시로 고정 페이지·공지를 보강하고 재심사를 요청해 'Getting ready'로 돌아갔습니다. 12-16 07:37 재확인에도 사이트 목록의 상태·Ads.txt(Not applicable)·마지막 업데이트(12-13 09:28)가 그대로이고 결과는 아직 없습니다(3일 경과, 이전 신청은 25일 소요). 같은 계정 다른 사이트 5곳도 상태 변동이 없습니다.",
    }
)

blog["recentPosts"] = [
    {
        "date": "2026.12.16",
        "title": "비트코인 4만5천달러, 근원 PPI 0.4%·달러지수 106이 눌렀다…원·달러 1,344원과 4만달러 지지선",
        "url": "https://tokenpilot.tistory.com/67",
        "category": "코인 뉴스",
        "source": "정기 실행",
    },
    {
        "date": "2026.12.15",
        "title": "오라클 실적 발표 결과(12월 15일 한국시간): 매출 EPS 예상 상회, RPO는 6,380억 달러로 감소",
        "url": "https://tokenpilot.tistory.com/66",
        "category": "미국 주식",
        "source": "12-15 08:11 별도 작업",
    },
    {
        "date": "2026.12.15",
        "title": "일본은행 금리 인상 1.50% D-3…'엔캐리 쇼크'와 다른 3가지, 비트코인·코스피 영향",
        "url": "https://tokenpilot.tistory.com/65",
        "category": "코인 뉴스",
        "source": "정기 실행",
    },
    {
        "date": "2026.12.14",
        "title": "이번주 미국 증시 일정 12월 14~18일: PPI·소매판매·쿼드러플 위칭·S&P500 편입 정리",
        "url": "https://tokenpilot.tistory.com/64",
        "category": "미국 주식",
        "source": "12-14 08:19 별도 작업",
    },
    {
        "date": "2026.12.14",
        "title": "비트코인 9주 연속 하락 끊나…주간 종가 4만6,400달러·이번 주 PPI와 3대 중앙은행 일정",
        "url": "https://tokenpilot.tistory.com/63",
        "category": "코인 뉴스",
        "source": "정기 실행",
    },
    {
        "date": "2026.12.13",
        "title": "네이버 두나무 합병, 12월 16일 공정위 전원회의…'거래소 지분 20%'와 남은 3관문",
        "url": "https://tokenpilot.tistory.com/58",
        "category": "가상자산 정책·세금",
        "source": "정기 실행",
    },
]

blog["notices"] = [
    "Search Console·AdSense는 2026-12-16 07:17~07:40에 Google 계정으로 직접 확인했습니다. 노출·클릭·평균 순위는 최근 28일(11/16~12/13) 값이고, 색인 수치는 12/11 갱신 보고서 기준입니다.",
    "AdSense: tokenpilot.tistory.com은 12-13 09:28 재심사 요청 후 'Getting ready(Review requested)'가 유지되고 있고 결과는 아직 없습니다(3일 경과). 같은 계정 사이트 6곳 중 승인(Ready)된 곳은 아직 없습니다.",
    "GA4: 12-15 사흘 연속 로딩 실패 뒤 12-16 07:29에 정상 로딩됐습니다. 최근 28일 활성 212명·조회 426회(7일 95명·139회), onulmaumtarot.kr 28일 활성 438명·조회 약 1,200회(7일 144명·382회)까지 확인했습니다. sajulens.kr·pickmind.kr·amirer21.github.io·eu-spoon.vercel.app은 이 계정에 GA4 속성이 없습니다.",
    "Search Console은 onulmaumtarot.kr·sajulens.kr·pickmind.kr 3곳만 소유권이 확인돼 있고, amirer21.github.io는 속성 목록에는 있으나 12-16 조회에서도 '접근 권한 없음'이었습니다. eu-spoon.vercel.app은 속성이 없습니다.",
    "누적 64건은 12-16 07:14 정기 실행이 근원 PPI·달러지수 106 글(/67)을 공개 발행한 결과입니다. 12-15 08:11 별도 경로로 올라온 오라클 실적 결과 글(/66)도 함께 반영했습니다.",
    "sajulens.kr/fortune/daily/는 12-16 07:36 현재에도 '2026년 12월 15일 (화)' 운세가 노출되고 있습니다. 오늘 자 재빌드는 실행되지 않았고(최근 실행 12-15 20:58), 정기 크론(00:15 KST)이 7시간 넘게 지난 시점입니다. 지시대로 수동 재빌드는 하지 않았습니다.",
]

webs = blog["websites"]
webs["checkedAt"] = "2026-12-16 07:36"
webs["summary"] = {"total": 5, "online": 5, "avgMs": 410}
webs["note"] = (
    "접속 상태·응답 속도는 2026-12-16 07:34~07:36 KST에 직접 조회한 값이고(리다이렉트 포함·1회 측정), Google 검색(Search Console)·애드센스·GA4도 같은 날 07:17~07:41에 Google 계정으로 직접 확인했습니다. "
    "노출·클릭·평균 순위는 최근 3개월(티스토리는 11/16~12/13인 28일) 값이고, 색인 수치는 12/11 갱신 보고서 기준입니다. "
    "5곳 모두 HTTP 200으로 응답했으나 sajulens.kr의 오늘의 운세는 12-15(화) 자로 남아 있습니다. "
    "참고로 색인·노출 상승은 onulmaumtarot.kr이 클릭 155→158·노출 3,562→3,605로 늘었고, sajulens.kr·pickmind.kr는 12-15와 같은 값입니다."
)

sites = {s["id"]: s for s in webs["sites"]}

# amirer21.github.io — 새 글 #188 (12-15 09:00 KST 배포)
a = sites["amirer21"]
a["status"] = 200
a["ms"] = 144
a["content"] = {
    "label": "최신 글",
    "title": "DeepSeek V4.1 Flash 1214 업데이트: 병렬 도구 호출·PC 조작·API 비용 확인법",
    "meta": "2026-12-15 08:57 발행(#188)",
    "url": "https://amirer21.github.io/ko/2026/ai/deepseek-v4-1-flash-1214-agent-guide/",
}
a["github"] = {
    "push": "2026-12-15 09:00",
    "commit": "docs: add DeepSeek V4.1 Flash 1214 agent guide (#188)",
    "ci": "Pages 배포 성공",
    "ciTone": "green",
    "ciAt": "2026-12-15 09:00",
}
a["searchConsole"] = {
    "registered": False,
    "status": "미등록",
    "note": "속성은 목록에 있으나 12-16 조회에서도 접근 권한 없음(소유권 미인증)",
}

# eu-spoon.vercel.app
e = sites["euspoon"]
e["status"] = 200
e["ms"] = 130
e["content"] = {
    "label": "화면",
    "title": "비회원 시작 화면·이유식 식단·기록 화면 정상 렌더링",
    "meta": "2026-12-16 07:35 확인 · 마지막 배포 12-13 00:37",
    "url": "https://eu-spoon.vercel.app/",
}
e["github"] = {
    "push": "2026-12-13 00:37",
    "commit": "feat: add ingredient cube preparation guides and release notes",
    "ci": "Vercel 자동 배포",
    "ciTone": "slate",
    "ciAt": None,
}

# onulmaumtarot.kr
t = sites["tarot"]
t["status"] = 200
t["ms"] = 728
t["content"] = {
    "label": "콘텐츠",
    "title": "2026 연말·겨울 특집 3종(결산·신년 목표·관계 정리) 노출",
    "meta": "2026-12-16 07:35 확인 · 마지막 배포 11-17 21:55",
    "url": "https://www.onulmaumtarot.kr/",
}
t["searchConsole"] = {
    "registered": True,
    "property": "onulmaumtarot.kr",
    "period": "2026-09-14~12-13",
    "clicks": 158,
    "impressions": 3605,
    "ctr": "4.4%",
    "avgPosition": 11.8,
    "indexed": 133,
    "notIndexed": 94,
    "indexUpdated": "2026-12-11",
}
t["analytics"] = {
    "status": "12-16 값",
    "property": "maum-tarot",
    "activeUsers28d": 438,
    "activeUsers7d": 144,
    "views28d": 1200,
    "views7d": 382,
    "views28dShort": True,
    "note": "12-16 07:44 조회 — 28일 활성 438명(+46.5%)·조회 약 1.2K, 7일 활성 144명·조회 382회(12-14 값 402·100명·1.3K·304에서 증가). GA4 화면이 조회수를 '1.2K'로 반올림해 표시합니다.",
}

# sajulens.kr
s = sites["sajulens"]
s["status"] = 200
s["ms"] = 365
s["content"] = {
    "label": "운세",
    "title": "띠별 오늘의 운세가 12월 15일 (화) 자로 남아 있음 — 오늘(12-16 수) 미반영",
    "meta": "07:36 확인 · 오늘 자 재빌드 미실행(최근 실행 12-15 20:58)",
    "url": "https://sajulens.kr/fortune/daily/",
}
s["github"] = {
    "push": "2026-11-17 21:54",
    "commit": "feat: place Coupang banner below free fortune submit button",
    "ci": "12-15 20:58 정기 실행 성공 · 오늘(12-16) 실행 없음",
    "ciTone": "amber",
    "ciAt": "2026-12-15 20:58",
}
s["searchConsole"] = {
    "registered": True,
    "property": "sajulens.kr",
    "period": "2026-09-14~12-13",
    "clicks": 21,
    "impressions": 169,
    "ctr": "12.4%",
    "avgPosition": 28.3,
    "indexed": 27,
    "notIndexed": 33,
    "indexUpdated": "2026-12-11",
}

# pickmind.kr
p = sites["pickmind"]
p["status"] = 200
p["ms"] = 686
p["content"] = {
    "label": "콘텐츠",
    "title": "'2026 한 해 결산 & 나의 마무리 유형' 등 결산 특집 테스트 노출",
    "meta": "2026-12-16 07:35 확인 · 마지막 배포 11-09 23:49",
    "url": "https://pickmind.kr/",
}
p["searchConsole"] = {
    "registered": True,
    "property": "pickmind.kr",
    "period": "2026-09-14~12-13",
    "clicks": 40,
    "impressions": 106,
    "ctr": "37.7%",
    "avgPosition": 23.0,
    "indexed": 6,
    "notIndexed": 2,
    "indexUpdated": "2026-12-11",
}

# ---------------------------------------------------------------- daycare (12-15 수치)
dc = data["daycare"]
dc["checkedAt"] = "2026-12-15 11:33"
dc["comparedTo"] = "2026-12-14"
dc["summary"]["waitingTotal"] = 622
dc["summary"]["note"] = (
    "0세반 정원에 여유가 있는 곳 6곳: 행복한(5자리, 단 전체 16/16 만실), 길동새순(3), 구립둔촌·이루니키즈(각 2), 엔젤·구립둔촌푸르지오(각 1). "
    "11곳 대기 합계는 622명(전일 623명)."
)
centers = {c["name"]: c for c in dc["centers"]}
centers["사랑어린이집"]["total"].update({"waiting": 83, "change": -1})
centers["구립길동어린이집"]["total"].update({"waiting": 60, "change": 1})
centers["이루니키즈어린이집"]["total"].update({"waiting": 81, "change": -1})
for name in ["엔젤어린이집", "구립둔촌어린이집", "행복한어린이집", "예맘어린이집",
             "구립둔촌푸르지오어린이집", "길동새순어린이집", "아기랑놀이랑어린이집", "이큐어린이집"]:
    centers[name]["total"]["change"] = 0
dc["note"] = (
    "12-15 11:33 점검(화요일)이 마지막 확인분입니다. 12-16 11:30 회차는 07:40 현재 실행 전입니다. "
    "현원은 11곳 모두 12-14와 같아 정보공시 0세반 재확인은 하지 않았고(엔젤 6/5·구립둔촌 6/4·사랑 9/9 만실·행복한 15/10·예맘 12/12 만실·둔촌푸르지오 6/5·길동새순 9/6·구립길동 6/6 만실·이루니키즈 6/4), "
    "신학기 모집 인원도 11곳 모두 그대로입니다. 대기 변동은 사랑 84→83(▼1)·이루니키즈 82→81(▼1)·구립길동 59→60(▲1)로 합계 623→622(▼1)입니다. "
    "행복한어린이집은 전체 16/16 만실 유지(0세반 15/10)입니다. 대기 인원은 전체 연령 합산입니다."
)

# ---------------------------------------------------------------- naver
nv = data["naver"]
nv["blocked"]["days"] = 13
nv["blocked"]["message"] = (
    "네이버 로그인 세션이 풀린 뒤 뜬 '영수증 보안 확인' 화면이 완료되지 않아 12-04부터 13일째 주문·리뷰 조회를 못 하고 있습니다. "
    "앞서 열어 둔 확인 창에서 정답 입력만 마치면 밀린 내역을 바로 이어서 확인합니다."
)
nv["note"] = (
    "포인트 기준: 구매 3,000원 이상은 텍스트 리뷰 50원, 사진·동영상 리뷰 150원. 3,000원 미만 주문은 적립 안내가 없습니다. "
    "12-15 19:00 점검도 보안 확인 대기로 조회하지 못했습니다(마지막 확인 12-03 19:01)."
)
nv["nextCheck"] = "오늘 19:00 회차 — 보안 확인이 남아 있으면 다시 조회하지 못합니다"

# ---------------------------------------------------------------- health (오늘 날씨·코스)
h = data["health"]
h["date"] = "2026-12-16"
h["dateLabel"] = "2026년 12월 16일 (수)"
h["weather"] = {
    "place": "서울 강동구",
    "low": "4℃",
    "high": "6℃",
    "apparent": "4℃ (07:34)",
    "precip": "하루 99% · 오후 76~81%",
    "sunrise": "07:38",
    "sunset": "17:14",
    "summary": "흐림 → 09시부터 이슬비, 16~18시 비, 4~6℃",
    "dust": {
        "level": "좋음",
        "pm10": 9,
        "pm25": 2,
        "measuredAt": "07시 강동구 측정소",
        "outlook": "PM10 9·PM2.5 2㎍/㎥ — 1시간·24시간 등급 모두 '좋음'.",
    },
    "advice": (
        "오늘은 하루 강수확률 99%(오후 76~81%)로 우산이 필요하고, 기온은 4~6℃에 머뭅니다. "
        "미세먼지는 좋음이지만 비 때문에 야외 8,000보는 권하지 않고, 지하도상가 실내 동선으로 바꿨습니다. "
        "기상청은 비가 17일 오전까지 이어지고 도로 살얼음·빙판길이 생길 수 있다고 알렸습니다(서울 육상 특보는 없음). "
        "18일부터는 흐리고 강수확률 0%라 야외 코스로 돌아갈 수 있습니다."
    ),
}
h["course"] = {
    "name": "을지로·명동 지하도상가 코스(비 오는 날 지하 전용)",
    "subtitle": "동대문역사문화공원역 9번 출구 → 을지로 쇼핑센터(을지로4가·을지로3가) → 을지로입구역 → 명동 지하쇼핑센터 → 명동역",
    "steps": 8000,
    "distance": "지상 도보 약 5.2km(약 6,900보) · 상가 통로·연결 몰까지 오가면 8,000보 이상(추정) · 1시간 20~50분",
    "open": "을지로 쇼핑센터 09:00~22:00(휴점 일요일·국경일, 통로 주중 05:00~익일 01:00) · 명동 지하쇼핑센터 09:00~22:00 연중무휴·통로 24시간 · 입장료 없음",
    "access": "집→둔촌동역 도보 14분 · 둔촌동역 09:37 → 5호선 방화 방면 직통 27분 → 동대문역사문화공원역 10:09 · 귀가 을지로4가역 13:14 → 5호선 마천 방면 30분 → 둔촌동역 13:42",
    "highlights": [
        "을지로 쇼핑센터는 20,334㎡·216개 점포로 을지로입구~을지로3가~동대문역사문화공원역을 지하로 관통해, 비를 맞지 않고 3.5km를 걸을 수 있습니다.",
        "명동 지하쇼핑센터(3,838㎡·61점포)는 롯데백화점 본점·에비뉴엘·롯데영플라자·소공지하도상가와 지하로 연결돼 왕복 동선을 늘리기 좋습니다.",
        "서울시설공단 상가 정보 기준 수요일은 정상 영업일입니다(을지로 쇼핑센터 휴점은 일요일·국경일). 인현 지하쇼핑센터는 공사 중으로 코스에서 뺐습니다.",
        "기상청은 오늘 비가 17일 오전까지 이어진다고 알렸고, 아침 제방·보도 살얼음에 유의하라고 했습니다. 지하 구간이라 젖은 노면 걱정은 없습니다.",
        "대기질은 PM10 9·PM2.5 2㎍/㎥로 좋음이라 지하 통로 환기 걱정 없이 걸을 수 있습니다.",
    ],
    "mapUrl": "https://place.map.kakao.com/18525453",
    "badge": "오늘 추천 · 비",
}
h["indoor"] = {
    "name": "을지입구·명동역 지하상가 연장 구간",
    "hours": "을지입구 쇼핑센터 07:00~18:00(통로 05:00~익일 01:00) · 명동역 지하쇼핑센터 09:00~22:00",
    "access": "2호선 을지로입구역 · 4호선 명동역 5·6번 출구에서 바로 이어짐",
    "reason": (
        "오늘 코스가 이미 실내라, 시간이 남으면 같은 지하망에서 더 걷는 연장 구간입니다. "
        "을지입구 쇼핑센터(66점포)와 명동역 지하쇼핑센터(2,215㎡·70점포)가 을지로·명동 지하 통로와 이어집니다."
    ),
    "badge": "비 대비",
    "advice": "내일(17일)도 낮까지 비 66% 예보라 같은 코스를 한 번 더 쓰기 좋고, 18일은 흐리고 강수확률 0%입니다.",
}
h["wrist"]["note"] = "오늘 22:30 알림이 예정돼 있습니다. 실내 코스로 8,000보를 채우셨다면 자정 전에 손목닥터9988에서 100p를 받아 두세요. 자정이 지나면 사라집니다."
h["note"] = (
    "날씨·대기질은 2026-12-16 07:34 재조회 기준입니다(아침 브리핑은 06:25). 날씨 Apple Weather, 대기질 AirKorea 07시 관측·강동구 측정소. "
    "지하도상가 운영시간·면적·점포 수는 서울시설공단 지하도상가 안내와 FAQ, 구간 거리·이동 시간은 카카오맵 도보 기준으로 확인했습니다. "
    "강수량(mm)은 Apple 데이터가 확률만 제공해 확인하지 못했습니다."
)

# ---------------------------------------------------------------- schedule
sch = data["schedule"]
sch["date"] = "2026-12-16"
items = {i["time"]: i for i in sch["items"]}
items["06:23"]["detail"] = "날씨·대기질·오늘 일정·8천보 코스(을지로·명동 지하도상가) 브리핑"
items["06:23"]["lastRun"] = "2026-12-16 06:31"
items["07:00"]["detail"] = "SEO 글 1건 공개 발행(64호 · 비트코인 4만5천달러·근원 PPI·달러지수 106)"
items["07:00"]["lastRun"] = "2026-12-16 07:14"
items["07:30"]["detail"] = "사이트 5곳·블로그·어린이집·날씨 최신화 후 GitHub Pages 배포"
items["07:30"]["today"] = "done"
items["07:30"]["todayLabel"] = "오늘 완료"
items["07:30"]["tone"] = "green"
items["07:30"]["lastRun"] = "2026-12-16 07:31"
items["11:30"]["today"] = "upcoming"
items["11:30"]["todayLabel"] = "11:30 예정"
items["11:30"]["tone"] = "cyan"
items["11:30"]["lastRun"] = "2026-12-15 11:33"
items["19:00"]["detail"] = "영수증 보안 확인 대기로 12-04부터 조회 못 함(13일째)"
items["19:00"]["today"] = "blocked"
items["19:00"]["todayLabel"] = "조회 차단"
items["19:00"]["tone"] = "amber"
items["19:00"]["lastRun"] = "2026-12-15 19:01"
items["22:30"]["today"] = "upcoming"
items["22:30"]["todayLabel"] = "22:30 예정"
items["22:30"]["tone"] = "cyan"
items["22:30"]["lastRun"] = "2026-12-15 22:31"

# ---------------------------------------------------------------- tasks
tasks = {t["id"]: t for t in data["tasks"]}
tasks["ga4-loading"].update(
    {
        "title": "GA4 보고서 로딩 복구(12-16)",
        "tone": "green",
        "status": "정상",
        "detail": "12-15까지 사흘 연속 'Loading…'에서 멈추던 GA4가 12-16 07:29 정상 로딩됐습니다. 속성 EZInvestDaily는 28일 활성 212명·조회 426회(12-14 185·425), maum-tarot은 28일 활성 438명·조회 약 1.2K(12-14 402·1.3K)로 새 값까지 읽었습니다.",
    }
)
tasks["sajulens-fortune"].update(
    {
        "title": "sajulens 오늘의 운세 미반영(2일째)",
        "detail": "12-16 07:36 현재 /fortune/daily/에 12-15(화) 운세가 그대로 노출됩니다. 정기 크론은 00:15 KST 예정이지만 최근 실행이 12-15 20:58·12-14 14:38·12-13 14:55로 14~20시간 늦게 돌고 있고, 오늘 실행은 아직 없습니다. 지시대로 수동 재빌드는 하지 않고 상태만 반영했습니다.",
    }
)
tasks["naver-security"].update(
    {
        "detail": "12-04에 열린 확인 창이 끝나지 않아 19:00 주문·리뷰 점검이 13일째 멈춰 있습니다. 정답 입력만 마치면 밀린 내역을 바로 확인합니다.",
    }
)
tasks["adsense-review"].update(
    {
        "detail": "12-12 19:04 'Low value content' 미승인 확인 → 12-13 09:28 고정 페이지·공지 보강 후 재심사 요청. 12-16 07:37 재확인에도 'Getting ready · Review requested'가 유지되고 결과는 없습니다(3일 경과, 이전 신청은 25일 소요).",
    }
)
tasks["amirer-sc"].update(
    {
        "detail": "속성은 Search Console 목록에 있지만 12-16 조회에서도 '접근 권한 없음'이라 검색 성과가 잡히지 않습니다(HTML 파일 인증 방식).",
    }
)
tasks["ga4-sc"].update(
    {
        "detail": "GA4 보고서는 12-16 정상 로딩됐지만, GA4 홈의 Search Console 연결 권장 카드는 EZInvestDaily·maum-tarot 두 속성에 계속 미연결로 떠 있습니다.",
    }
)

# ---------------------------------------------------------------- links / footer
for link in data["links"]:
    if link["label"] == "안양천":
        link.update(
            {
                "icon": "🚇",
                "label": "을지로 지하상가",
                "sub": "오늘 걷기 코스 · 카카오맵",
                "url": "https://place.map.kakao.com/18525453",
            }
        )

data["footer"]["nextUpdates"] = [
    {"time": "오늘 11:30", "label": "어린이집 대기 현황 점검"},
    {"time": "오늘 19:00", "label": "네이버 주문·리뷰 점검(조회 차단)"},
    {"time": "오늘 22:30", "label": "손목닥터9988 포인트 알림"},
    {"time": "내일 06:23", "label": "아침 브리핑"},
    {"time": "내일 07:00", "label": "티스토리 블로그 자동 발행"},
]

SRC.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("dashboard.json 12-16 갱신 완료")
print(f"  블로그 {blog['totalPosts']}건 · 사이트 {len(webs['sites'])}곳 · 어린이집 {len(dc['centers'])}곳 · 대기 {dc['summary']['waitingTotal']}명")
