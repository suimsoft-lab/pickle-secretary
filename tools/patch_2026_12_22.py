#!/usr/bin/env python3
"""2026-12-22(화) 비서실 대시보드 일일 갱신 패치.

dashboard.json 을 읽어 오늘 확인한 값으로 갱신합니다.
실행: python3 tools/patch_2026_12_22.py && python3 tools/sync_fallback.py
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
    meta["updatedAt"] = "2026-12-22T07:45:00+09:00"
    meta["updatedDateLabel"] = "2026년 12월 22일 (화)"
    meta["updatedTimeLabel"] = "07:45"
    meta["sourceNote"] = (
        "2026-12-22 07:34~07:45 직접 점검 — 티스토리 73건(오늘 발행은 로그인 캡차로 차단) · "
        "운영 사이트 5곳(사주 오늘 자 07:35 반영) · Search Console·AdSense·GA4 조회 · "
        "어린이집 11곳(12-21 수치) · 흐림 -1~6℃ · 스타필드 시티 위례 실내 코스"
    )

    # ---------- kpis ----------
    kpis = {k["id"]: k for k in data["kpis"]}
    kpis["blog"]["value"] = "73"
    kpis["blog"]["sub"] = "색인 93건 · 노출 392회 · 방문 388명(12-22 확인)"
    kpis["sites"]["sub"] = "5곳 모두 200 정상 · 사주 운세 오늘 자 반영"
    kpis["daycare"]["sub"] = "명일로 9곳 · 진황도로 2곳 · 대기 621명"
    kpis["naver"]["sub"] = "12-03 확인 기준 · 조회 19일 차단"
    kpis["schedule"]["sub"] = "06:27 브리핑 · 07:00 발행 차단 · 22:30 손목닥터"

    # ---------- blog ----------
    blog = data["blog"]
    blog["totalPosts"] = 73
    blog["latest"] = {
        "date": "2026-12-21T08:17:39+09:00",
        "dateLabel": "2026.12.21 08:17",
        "title": "2026 미국 주식 양도소득세 매도 마감일은 12월 29일: 한국시간 기준·250만원 공제·손익통산 절세 전략 총정리",
        "url": "https://tokenpilot.tistory.com/76",
        "category": "미국 주식",
        "series": "별도 작업",
        "verified": "RSS 제목·발행 시각(08:17:39)·sitemap(/76) 확인",
    }

    stats = {s["label"]: s for s in blog["stats"]}
    stats["누적 발행"]["value"] = "73"
    stats["누적 발행"]["hint"] = "2026-12-21 08:17 기준 · 12-21 별도 1건 추가(오늘 12-22 정기 실행도 캡차로 미발행)"
    stats["색인된 페이지"]["value"] = "93"
    stats["색인된 페이지"]["hint"] = "미색인 16건 · 12-18 갱신 보고서(12-22 확인)"
    stats["검색 노출"]["value"] = "392"
    stats["검색 노출"]["hint"] = "최근 3개월(11/16~12/19) · 클릭 4 · CTR 1%"
    stats["평균 순위"]["value"] = "12.7"
    stats["평균 순위"]["hint"] = "최근 3개월 (12-21 12.6 → 12.7)"
    stats["평균 순위"]["trend"] = "down"
    stats["GA4 활성 사용자"]["value"] = "388"
    stats["GA4 활성 사용자"]["hint"] = "최근 28일 · 07:07 조회(7일 228명·조회 245회)"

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
        "robots.txt 차단 3·기타 4xx 1이고, 12-22 07:07 조회에서도 같은 값이었습니다."
    )

    sc = blog["searchConsole"]
    sc["period"] = "최근 3개월 (2026-11-16 ~ 12-19 데이터)"
    sc["clicks"] = 4
    sc["impressions"] = 392
    sc["ctr"] = "1%"
    sc["avgPosition"] = 12.7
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
        "12-22 07:06 조회: 최근 3개월 노출 392·클릭 4·CTR 1%·평균 12.7위 — 12-21(389·4·1%·12.6)보다 "
        "노출 3건 늘고 평균 순위는 0.1단 내렸습니다. 데이터 구간이 12/19까지로 하루 늘었고 클릭은 4건 "
        "그대로입니다. 상위 검색어 22행 중 '업비트 상장빔'이 노출 2→4로 늘었고 나머지 순위는 같습니다."
    )

    ga = blog["ga4"]
    ga["property"] = "EZInvestDaily · 12-22 조회"
    ga["last28"] = {"activeUsers": 388, "views": 553, "sessions": None, "organic": None, "direct": None}
    ga["last7"] = {"activeUsers": 228, "views": 245, "sessions": None, "organic": None, "direct": None}
    ga["note"] = (
        "12-22 07:06~07:08 GA4 정상 로딩(7일 연속). 최근 28일 활성 388명(+948.6%)·이벤트 2K·조회 553회"
        "(12-21 358·1.8K·526), 최근 7일 활성 228명(+196.1%)·조회 245회(+97.6%)·이벤트 942(+119.6%). "
        "7일 국가 한국 53·미국 38·독일 25·인도 22·일본 16·네덜란드 14·영국 13, 세션 채널 Direct 202"
        "(+236.7%)·Organic Search 33(+13.8%)·Organic Social 2·Referral 2, 소스 (direct)/(none) 202·"
        "daum/organic 29·google/organic 3·suimsoft-lab.github.io/referral 2·t.co/referral 2·bing/organic 1. "
        "GA4–Search Console 속성 연결은 계속 미연결입니다."
    )
    ga["stale"] = False
    ga["checkedAt"] = "2026-12-22 07:07"
    ga["status"] = "정상"

    ads = blog["adsense"]
    ads["days"] = 9
    ads["note"] = (
        "12-12 19:04 'Needs attention · Low value content'를 확인한 뒤 12-13 09:28 성학 님 지시로 "
        "고정 페이지·공지를 보강하고 재심사를 요청해 'Getting ready'로 돌아갔습니다. 12-22 07:07 "
        "재확인에도 사이트 목록의 상태·Ads.txt(Not applicable)·마지막 업데이트(12-13 09:28)가 그대로이고 "
        "결과는 아직 없습니다(9일 경과, 이전 신청은 25일 소요). 같은 계정 다른 사이트 5곳도 상태 변동이 없습니다."
    )

    blog["recentPosts"] = [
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
        {
            "date": "2026.12.18",
            "title": "비트코인 4만6천달러 회복·이더리움 10% 급등…'숏 스퀴즈' 반등, ETF 5일 순유출과 오늘 일본은행이 변수",
            "url": "https://tokenpilot.tistory.com/71",
            "category": "코인 뉴스",
            "source": "정기 실행",
        },
        {
            "date": "2026.12.17",
            "title": "AMD 주가 급등 이유: 트럼프 시진핑 반도체 수출 확대 발언에 9% 상승, 러트닉 청문회가 다음 변수",
            "url": "https://tokenpilot.tistory.com/70",
            "category": "미국 주식",
            "source": "12-17 08:13 별도 작업",
        },
        {
            "date": "2026.12.17",
            "title": "미국 11월 소매판매 보합·통제군 0.7%…1월 금리 인상 80.4%·달러지수 106.65에 비트코인 4만2천달러 저점 후 반등",
            "url": "https://tokenpilot.tistory.com/69",
            "category": "코인 뉴스",
            "source": "정기 실행",
        },
    ]

    blog["notices"] = [
        "Search Console·AdSense는 2026-12-22 07:06~07:08에 Google 계정으로 직접 확인했습니다. 티스토리 노출·클릭·평균 순위는 최근 3개월(11/16~12/19) 값이고, 색인 수치는 12/18 갱신 보고서(93/16) 기준입니다. 사이트 3곳의 노출·클릭은 최근 3개월(9/20~12/19) 값입니다.",
        "AdSense: tokenpilot.tistory.com은 12-13 09:28 재심사 요청 후 'Getting ready(Review requested)'가 유지되고 있고 결과는 아직 없습니다(9일 경과). 같은 계정 사이트 6곳 중 승인(Ready)된 곳은 아직 없습니다.",
        "GA4: 12-22 07:06~07:42 조회 — 정상 로딩(7일 연속). 최근 28일 활성 388명·조회 553회(7일 228명·245회), onulmaumtarot.kr 28일 활성 416명·조회 942회(7일 64명·106회)까지 확인했습니다. sajulens.kr은 12-18 PR #4로 사이트에 GA4 태그가 추가됐지만 이 계정의 GA4 계정 4개·속성 어디에도 사주렌즈 웹 속성·스트림이 없어 수치가 잡히지 않습니다. pickmind.kr·amirer21.github.io·eu-spoon.vercel.app은 이 계정에 GA4 속성이 없습니다.",
        "Search Console은 onulmaumtarot.kr·sajulens.kr·pickmind.kr 3곳만 소유권이 확인돼 있고(3개월 클릭 179·노출 3,929·평균 11.5 / 21·170·23.1 / 39·105·23.5), amirer21.github.io는 속성 목록에는 있으나 12-22 조회에서도 '접근 권한 없음'이었습니다. eu-spoon.vercel.app은 속성 목록에 없습니다.",
        "누적 73건은 12-19 07:13 정기 실행(/73)·앤트로픽(/74)·크리스마스 휴장일(/75)에 이어 12-21 08:17 별도 경로로 올라온 /76(미국 주식 양도소득세 매도 마감일, 미국 주식)이 더해진 수입니다. 12-20~12-22 사흘 연속 정기 실행은 카카오 로그인 지도 캡차(DKAPTCHA)로 발행하지 못했습니다(오늘 원고는 work/2026-12-22에 준비).",
        "sajulens.kr/fortune/daily/는 12-22 07:32에는 '2026년 12월 21일 (월)' 자가 그대로였으나, Daily fortune rebuild 정기 실행(run 50915660034)이 07:34:05~07:35:19 KST에 성공하면서 07:35 조회부터 '2026년 12월 22일 (화)' 경오(庚午)일 운세로 반영됐습니다(예정 00:15보다 약 7시간 19분 지연). 지시대로 수동 재빌드는 하지 않았습니다. saju-web #5·maum-tarot #4(셀프 환불)·PickMind #2 PR은 계속 draft 미머지 상태입니다.",
    ]

    # ---------- websites ----------
    websites = blog["websites"]
    websites["checkedAt"] = "2026-12-22 07:34"
    websites["summary"] = {"total": 5, "online": 5, "avgMs": 461}
    websites["note"] = (
        "접속 상태·응답 속도는 2026-12-22 07:34 KST에 직접 조회한 값이고(리다이렉트 포함·1회 측정), "
        "Google 검색(Search Console)·애드센스·GA4도 같은 날 07:06~07:42에 Google 계정으로 직접 확인했습니다. "
        "노출·클릭·평균 순위는 최근 3개월(티스토리는 11/16~12/19 데이터, 사이트는 9/20~12/19) 값이고, "
        "색인 수치는 12/18 갱신 보고서 기준입니다. "
        "5곳 모두 HTTP 200으로 응답했고 sajulens.kr의 오늘의 운세는 07:35부터 12-22(화) 경오일 자로 반영됐습니다"
        "(07:32까지 미반영 → 정기 재빌드가 00:15 예정보다 7시간 늦게 07:34~07:35 성공). "
        "amirer21.github.io에는 12-21 웹 보안 기초 01~05 연재(5편)와 12-22 00:13 HTTP·HTTPS 보강 커밋이 올라왔고, "
        "eu-spoon 마지막 푸시는 12-21 00:16 그대로입니다. "
        "onulmaumtarot.kr 179클릭·3,929노출(172·3,876에서 증가)·4.6%·11.5위, "
        "sajulens.kr 21·170·12.4%·23.1위, pickmind.kr 39·105·37.1%·23.5위(변동 없음)입니다. "
        "saju-web #5·maum-tarot #4(셀프 환불)·PickMind #2 PR은 계속 draft 미머지입니다."
    )

    sites = {s["id"]: s for s in websites["sites"]}

    am = sites["amirer21"]
    am["status"] = 200
    am["ms"] = 164
    am["content"] = {
        "label": "최신 글",
        "title": "[웹 보안 기초 05] 인코딩과 암호화 — Hash, Encryption, Signature, TLS의 차이",
        "meta": "2026-12-21 웹 보안 기초 01~05 연재 푸시 · 12-22 00:13 HTTP·HTTPS 보강 배포",
        "url": "https://amirer21.github.io/ko/2026/security/security-05-encoding-hashing-encryption-signature/",
    }
    am["github"] = {
        "push": "2026-12-22 00:13",
        "commit": "docs(security): explain HTTP transport limits and HTTPS TLS protection",
        "ci": "Pages 배포 성공",
        "ciTone": "green",
        "ciAt": "2026-12-22 00:13",
    }
    am["searchConsole"] = {
        "registered": False,
        "status": "미등록",
        "note": "속성은 목록에 있으나 12-22 조회에서도 접근 권한 없음(소유권 미인증)",
    }

    eu = sites["euspoon"]
    eu["status"] = 200
    eu["ms"] = 113
    eu["content"]["meta"] = "2026-12-22 07:34 확인 · 마지막 푸시 12-21 00:16"
    eu["github"] = {
        "push": "2026-12-21 00:16",
        "commit": "feat: manage and persist ingredient records",
        "ci": "Vercel 자동 배포",
        "ciTone": "slate",
        "ciAt": None,
    }

    ta = sites["tarot"]
    ta["status"] = 200
    ta["ms"] = 792
    ta["content"] = {
        "label": "콘텐츠",
        "title": "무료 연애 타로·오늘의 타로 메인 화면과 결산·신년 특집 노출",
        "meta": "2026-12-22 07:34 확인 · 마지막 푸시 12-19 00:58(Search Console 인증 파일)",
        "url": "https://www.onulmaumtarot.kr/",
    }
    ta["github"] = {
        "push": "2026-12-19 00:58",
        "commit": "chore: add Google Search Console verification file",
        "ci": "Vercel 자동 배포",
        "ciTone": "slate",
        "ciAt": None,
    }
    ta["searchConsole"] = {
        "registered": True,
        "property": "onulmaumtarot.kr",
        "period": "2026-09-20~12-19",
        "clicks": 179,
        "impressions": 3929,
        "ctr": "4.6%",
        "avgPosition": 11.5,
        "indexed": 133,
        "notIndexed": 94,
        "indexUpdated": "2026-12-18",
    }
    ta["analytics"] = {
        "status": "ok",
        "property": "maum-tarot",
        "activeUsers28d": 416,
        "activeUsers7d": 64,
        "views28d": 942,
        "views7d": 106,
        "views28dShort": False,
        "note": "12-22 07:41~07:42 조회 — 28일 활성 416명(+46.0%)·조회 942회(-35.7%)·이벤트 3.6K, 7일 활성 64명(-50.4%)·조회 106회(-69.3%)·이벤트 383(-67.7%, 12-21 99·152에서 감소). 7일 세션 채널은 Direct 53·Organic Search 13·Organic Social 3·AI Assistant 1입니다.",
        "asOf": "2026-12-22 07:42 조회",
    }

    sa = sites["sajulens"]
    sa["status"] = 200
    sa["ms"] = 479
    sa["content"] = {
        "label": "운세",
        "title": "띠별 오늘의 운세 2026년 12월 22일 (화) 정상 반영 — 경오일",
        "meta": "07:35 확인 · 07:32까지 12-21 자 → 정기 재빌드가 07:34~07:35 성공(예정 00:15보다 7시간 지연)",
        "url": "https://sajulens.kr/fortune/daily/",
    }
    sa["github"] = {
        "push": "2026-12-19 00:58",
        "commit": "PR #4 GA4 측정·사업자 정보 머지 + Search Console 인증 파일",
        "ci": "12-22 07:35 정기 실행 성공 · 오늘 자 반영",
        "ciTone": "green",
        "ciAt": "2026-12-22 07:35",
    }
    sa["searchConsole"] = {
        "registered": True,
        "property": "sajulens.kr",
        "period": "2026-09-20~12-19",
        "clicks": 21,
        "impressions": 170,
        "ctr": "12.4%",
        "avgPosition": 23.1,
        "indexed": 27,
        "notIndexed": 33,
        "indexUpdated": "2026-12-18",
    }
    sa["analytics"] = {
        "status": "미연결",
        "note": "12-18 23:22 PR #4로 GA4 측정 태그가 사이트에 붙었지만(12-22 확인), 이 계정의 GA4 속성 목록(계정 4개)에는 사주렌즈 웹 속성·스트림이 없어 수치가 잡히지 않습니다.",
    }

    pi = sites["pickmind"]
    pi["status"] = 200
    pi["ms"] = 756
    pi["content"] = {
        "label": "콘텐츠",
        "title": "'PickMind 심리 테스트' 메인과 결산·연애 테스트 노출",
        "meta": "2026-12-22 07:34 확인 · 마지막 푸시 12-18 01:38(PR #1 머지)",
        "url": "https://pickmind.kr/",
    }
    pi["github"] = {
        "push": "2026-12-18 01:38",
        "commit": "PR #1 모바일 시작 버튼·검색 제목·퀴즈 퍼널 머지 (Update README.md)",
        "ci": "Actions 없음",
        "ciTone": "slate",
        "ciAt": None,
    }
    pi["searchConsole"] = {
        "registered": True,
        "property": "pickmind.kr",
        "period": "2026-09-20~12-19",
        "clicks": 39,
        "impressions": 105,
        "ctr": "37.1%",
        "avgPosition": 23.5,
        "indexed": 6,
        "notIndexed": 2,
        "indexUpdated": "2026-12-18",
    }

    # ---------- daycare ----------
    dc = data["daycare"]
    dc["checkedAt"] = "2026-12-21 11:33"
    dc["comparedTo"] = "2026-12-20"
    dc["summary"]["waitingTotal"] = 621
    dc["summary"]["note"] = (
        "0세반 정원에 여유가 있는 곳 6곳: 행복한(5자리, 단 전체 16/16 만실), 길동새순(3), "
        "구립둔촌·이루니키즈(각 2), 엔젤·구립둔촌푸르지오(각 1). 11곳 대기 합계는 621명(전일과 동일)."
    )
    waiting = {
        "엔젤어린이집": (34, 0),
        "구립둔촌어린이집": (205, 0),
        "사랑어린이집": (82, 0),
        "행복한어린이집": (14, 1),
        "예맘어린이집": (38, 0),
        "구립둔촌푸르지오어린이집": (87, -1),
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
        "12-21 11:33 점검(월요일)이 마지막 확인분입니다(오늘 12-22 11:30 회차는 실행 전). "
        "아이사랑 입소대기 신청 페이지의 지역 선택 위젯이 정상 작동해 서울특별시>강동구>명일로·진황도로로 직접 조회했고, "
        "정원·현원·대기·신학기 모집 인원을 모두 12-21 값으로 확인했습니다. "
        "11곳 모두 현원 변동이 없어 정보공시 0세반 재확인은 생략했고(엔젤 6/5·구립둔촌 6/4·사랑 9/9 만실·행복한 15/10·"
        "예맘 12/12 만실·둔촌푸르지오 6/5·길동새순 9/6·구립길동 6/6 만실·이루니키즈 6/4), "
        "대기 변동은 행복한 13→14(▲1)·구립둔촌푸르지오 88→87(▼1)로 합계 621→621(변동 없음)이며 나머지 9곳은 변동 없습니다. "
        "신학기 모집 인원은 11곳 모두 변동 없습니다. 행복한어린이집은 전체 16/16 만실 유지(0세반 15/10)입니다. "
        "대기 인원은 전체 연령 합산입니다."
    )

    # ---------- naver ----------
    nv = data["naver"]
    nv["lastChecked"] = "2026-12-03 19:01"
    nv["nextCheck"] = "오늘 19:00 회차 — 보안 확인이 남아 있으면 다시 조회하지 못합니다"
    nv["blocked"]["days"] = 19
    nv["blocked"]["message"] = (
        "네이버 로그인 세션이 풀린 뒤 뜬 '영수증 보안 확인' 화면이 완료되지 않아 12-04부터 19일째 "
        "주문·리뷰 조회를 못 하고 있습니다. 앞서 열어 둔 확인 창에서 정답 입력만 마치면 밀린 내역을 바로 이어서 확인합니다."
    )
    nv["note"] = (
        "포인트 기준: 구매 3,000원 이상은 텍스트 리뷰 50원, 사진·동영상 리뷰 150원. 3,000원 미만 주문은 적립 안내가 없습니다. "
        "12-21 19:00 점검도 보안 확인 대기로 조회하지 못했습니다(마지막 확인 12-03 19:01)."
    )

    # ---------- health ----------
    h = data["health"]
    h["date"] = "2026-12-22"
    h["dateLabel"] = "2026년 12월 22일 (화)"
    h["weather"] = {
        "place": "서울 강동구",
        "low": "-1℃",
        "high": "6℃",
        "apparent": "-1℃ (06:22)",
        "precip": "강수확률 0% · 시간대 0%",
        "sunrise": "07:42",
        "sunset": "17:17",
        "summary": "흐림, -1~6℃ · 강수확률 0% · 특보 없음",
        "dust": {
            "level": "나쁨",
            "pm10": 52,
            "pm25": 38,
            "measuredAt": "06시 강동구 측정소",
            "outlook": "PM10 52·PM2.5 38㎍/㎥ — PM10은 '보통', PM2.5는 1시간 등급 '나쁨'(24시간 이동평균은 '보통'). 국립환경과학원 05시 예보는 오늘·내일(12-23) 서울 PM10 '보통'·PM2.5 '나쁨' 예상. 서울시 대기오염 주의보·경보는 발령 없음.",
        },
        "advice": "현재(06:22) 흐림 -1℃·체감 -1℃, 낮 최고 6℃(14~15시)로 어제(-6~3℃)보다 덜 춥고 강수확률은 하루 종일 0%입니다. 다만 오늘·내일 서울 PM2.5가 '나쁨' 예보이고 강동구 06시 관측도 '나쁨'(38㎍/㎥)이라 야외 대신 실내 걷기 코스로 정했습니다. 기상특보는 없습니다(기상청 06:24 확인).",
    }
    h["course"] = {
        "name": "스타필드 시티 위례 실내 도보 코스",
        "subtitle": "집 → 둔촌동역 → 5호선 4정거장(개롱역) → 지선버스 3217 → 스타필드시티.위례스타힐스 하차 → B1 PK마켓·쇼핑몰 → 1F → 2F → 3F → 4F → B2 트레이더스 → B1 순환",
        "steps": 8000,
        "distance": "실내 순환 약 5.5~6.5km, 8,000보 내외(건축면적 기반 추정, 공식 수치 아님) · B1~4F 5개 층 2바퀴(약 3.5~4.2km) + B2 트레이더스 1~2바퀴(약 1.5~2km)",
        "open": "12월 22일 화요일 10:00~22:00 정상 영업 · 365일 연중 무휴(백화점·트레이더스 별도) · 입장 무료 · 트레이더스 B2 10:00~23:00(둘째·넷째 수요일 휴점 → 오늘 화요일은 영업) · 신세계백화점 B1~3F 11:00~21:00 · 별마당 키즈 2F 10:00~22:00(무료)",
        "access": "집→둔촌동역 도보 8분(506m) → 5호선 마천방면 4정거장 8분 → 개롱역 3번 출구 → 지선버스 3217 11정거장 10분 → 스타필드시티.위례스타힐스 하차 → 도보 86m·1분, 총 43분 · 대안 57분(중앙보훈병원역 1번 출구 38번 버스) · 귀가 12:00 기준 57분(38번 → 중앙보훈병원역) · 운임 미확인",
        "highlights": [
            "스타필드 시티 위례 공식 운영시간 페이지에서 오늘(12월 22일 화요일) 10:00~22:00 정상 영업·365일 연중 무휴·입장 무료를 확인했습니다. 경기도 하남시 위례대로 200(학암동)에 있습니다.",
            "규모는 지하 6층~지상 10층, 건축면적 10,635.56㎡, 연면적 160,322.15㎡입니다. B2~B3 트레이더스, B1 PK마켓·쇼핑몰·F&B, 1F~4F 쇼핑몰·F&B 순으로 실내 순환 동선을 만들 수 있습니다.",
            "실내 도보 거리는 공식 자료가 없어 건축면적(약 100m×100m)으로 추정하면 B1~4F 5개 층 2바퀴(약 3.5~4.2km) + B2 트레이더스 1~2바퀴(약 1.5~2km) = 약 5.5~6.5km·8,000보 내외입니다(공식 수치 아님).",
            "오늘 서울 PM2.5는 '나쁨'(강동구 06시 38㎍/㎥)이고 내일(12-23)까지 이어진다는 예보라, 바깥 공기를 피해 실내에서 걷는 편이 좋습니다. 기온은 -1~6℃, 강수확률은 0%입니다.",
            "대중교통은 둔촌동역에서 5호선 4정거장→개롱역에서 지선버스 3217로 43분입니다. 점심시간대(12~13시) 푸드코트는 붐빌 수 있습니다.",
        ],
        "mapUrl": "https://maps.google.com/?cid=36118021465080333",
        "badge": "오늘 추천 · 미세먼지 실내",
    }
    h["indoor"] = {
        "name": "스타필드 시티 위례 푸드코트·별마당 키즈(코스 중 휴식)",
        "hours": "스타필드 10:00~22:00 · 별마당 키즈 2F 10:00~22:00(무료) · 아쿠아필드 3F 찜질스파 10:00~20:00(별도 요금)",
        "access": "지선버스 3217로 스타필드시티.위례스타힐스 하차 후 도보 1분",
        "reason": "오늘 코스가 이미 실내라, 중간에 쉬어 갈 공간을 곁들였습니다. B1 푸드코트 좌석과 2F 별마당 키즈(무료 놀이 공간)에서 잠시 머물 수 있습니다.",
        "badge": "휴식",
        "advice": "기온이 -1~6℃로 어제보다 덜 춥지만 PM2.5 '나쁨'이라 오늘은 실내 순환(약 5.5~6.5km·8,000보 내외)으로 채우고, 오후에 공기가 나아지면 내일(12-23) 야외 코스로 돌아가는 편이 좋습니다.",
    }
    h["wrist"]["note"] = (
        "오늘 22:30 알림이 예정돼 있습니다. 스타필드 시티 위례 실내 순환 코스 약 5.5~6.5km(8,000보 내외 환산)로 8,000보에 닿는 코스이니, "
        "자정 전에 손목닥터9988에서 100p를 받아 두세요. 자정이 지나면 사라집니다."
    )
    h["note"] = (
        "날씨·대기질은 2026-12-22 06:22 아침 브리핑 조회 기준입니다. 날씨 Apple Weather, 대기질 AirKorea 06시 "
        "관측·강동구 측정소, 예보는 국립환경과학원 확인. 코스 정보·운영 시간·요금은 스타필드 공식 운영시간·층별 안내 "
        "페이지와 Google Maps로 확인했고, 실내 도보 거리·걸음수는 건축면적 기반 추정치입니다."
    )

    # ---------- schedule ----------
    sch = data["schedule"]
    sch["date"] = "2026-12-22"
    items = {i["action"]: i for i in sch["items"]}
    b = items["☀️ 아침 브리핑"]
    b["detail"] = "날씨·대기질·오늘 일정·8천보 코스(스타필드 시티 위례 실내) 브리핑"
    b["today"] = "done"
    b["todayLabel"] = "오늘 완료"
    b["tone"] = "green"
    b["lastRun"] = "2026-12-22 06:27"

    t = items["🪙 티스토리 암호화폐 블로그 자동 운영"]
    t["detail"] = "자동 발행 차단 — 카카오 로그인 지도 캡차로 3일 연속 미발행(원고·조사 완료)"
    t["today"] = "blocked"
    t["todayLabel"] = "미발행"
    t["tone"] = "amber"
    t["lastRun"] = "2026-12-22 07:16"

    d = items["🖥️ 비서실 대시보드 일일 갱신"]
    d["detail"] = "사이트 5곳·블로그·어린이집·날씨 최신화 후 GitHub Pages 배포"
    d["today"] = "done"
    d["todayLabel"] = "오늘 완료"
    d["tone"] = "green"
    d["lastRun"] = "2026-12-22 07:45"

    k = items["🏫 명일로 어린이집 대기 현황 점검"]
    k["today"] = "upcoming"
    k["todayLabel"] = "11:30 예정"
    k["tone"] = "cyan"
    k["lastRun"] = "2026-12-21 11:33"

    n = items["🛍️ 네이버 주문 점검"]
    n["detail"] = "영수증 보안 확인 대기로 12-04부터 조회 못 함(19일째)"
    n["today"] = "blocked"
    n["todayLabel"] = "조회 차단"
    n["tone"] = "amber"
    n["lastRun"] = "2026-12-21 19:01"

    w = items["🏃 손목닥터9988 포인트 적립 알림"]
    w["today"] = "upcoming"
    w["todayLabel"] = "22:30 예정"
    w["tone"] = "cyan"
    w["lastRun"] = "2026-12-21 22:31"

    # ---------- tasks ----------
    tasks = {t["id"]: t for t in data["tasks"]}
    tasks["adsense-review"]["detail"] = (
        "12-12 19:04 'Low value content' 미승인 확인 → 12-13 09:28 고정 페이지·공지 보강 후 재심사 요청. "
        "12-22 07:07 재확인에도 'Getting ready · Review requested'가 유지되고 결과는 없습니다"
        "(9일 경과, 이전 신청은 25일 소요)."
    )
    tasks["naver-security"]["detail"] = (
        "12-04에 열린 확인 창이 끝나지 않아 19:00 주문·리뷰 점검이 19일째 멈춰 있습니다. "
        "정답 입력만 마치면 밀린 내역을 바로 확인합니다."
    )
    tasks["ga4-sc"]["detail"] = (
        "GA4 보고서는 12-22에도 정상 로딩됐지만(7일 연속), Search Console 연결 권장 카드는 EZInvestDaily·maum-tarot 두 속성에 계속 미연결로 떠 있습니다."
    )
    tasks["amirer-sc"]["detail"] = (
        "속성은 Search Console 목록에 있지만 12-22 조회에서도 '접근 권한 없음'이라 검색 성과가 잡히지 않습니다(HTML 파일 인증 방식)."
    )
    tasks["sajulens-ga4"]["detail"] = (
        "12-18 23:22 saju-web PR #4 머지로 sajulens.kr 페이지에 GA4 측정 태그가 붙었지만, "
        "이 Google 계정의 GA4 계정 4개·속성 어디에도 사주렌즈 웹 속성·스트림이 보이지 않아 수치가 잡히지 않습니다. "
        "측정 ID가 어느 계정 속성인지 확인이 필요합니다."
    )
    tasks["pickmind-ads"]["detail"] = (
        "pickmind.kr·onulmaumtarot.kr·sajulens.kr·babyready.kr 4곳이 'Needs attention · Low value content'"
        "(Ads.txt Not found)이고, tokenpilot.tistory.com(재심사 요청)·naejipmaryeon.tistory.com은 'Getting ready'입니다."
    )
    tasks["tistory-login"]["detail"] = (
        "12-20~12-22 사흘 연속 정기 발행이 카카오 로그인 지도 캡차(DKAPTCHA)로 막혀 미발행 상태입니다. "
        "성학 님이 계실 때 로그인(비밀번호 + 지도 캡차)을 한 번 마치면 세션이 살아나 다음 정기 실행부터 정상 발행됩니다. "
        "오늘 원고(비트코인 4만5,000달러 하회·23일 PCE·25일 옵션 만기)는 work/2026-12-22에 준비돼 있습니다."
    )
    data["tasks"] = [tasks[k] for k in [
        "adsense-review", "naver-security", "child-register", "review-mega",
        "ga4-sc", "amirer-sc", "sajulens-ga4", "pickmind-ads", "tistory-login",
    ]]

    # ---------- links ----------
    for link in data["links"]:
        if link["label"] == "고덕수변생태공원 산책":
            link["icon"] = "🏬"
            link["label"] = "스타필드 시티 위례 산책"
            link["sub"] = "오늘 걷기 코스 · 지도"
            link["url"] = "https://maps.google.com/?cid=36118021465080333"

    # ---------- footer ----------
    data["footer"]["nextUpdates"] = [
        {"time": "오늘 11:30", "label": "어린이집 대기 현황 점검"},
        {"time": "오늘 19:00", "label": "네이버 주문·리뷰 점검(조회 차단)"},
        {"time": "오늘 22:30", "label": "손목닥터9988 포인트 알림"},
        {"time": "내일 06:23", "label": "아침 브리핑"},
        {"time": "내일 07:00", "label": "티스토리 블로그 자동 발행"},
    ]

    SRC.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("dashboard.json 갱신 완료 (2026-12-22)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
