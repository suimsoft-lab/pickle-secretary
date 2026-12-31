#!/usr/bin/env python3
"""2027-01-01(금) 비서실 대시보드 일일 갱신 패치.

dashboard.json 을 읽어 오늘 확인한 값으로 갱신합니다.
실행: python3 tools/patch_2027_01_01.py && python3 tools/sync_fallback.py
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
    meta["updatedAt"] = "2027-01-01T08:00:00+09:00"
    meta["updatedDateLabel"] = "2027년 1월 1일 (금)"
    meta["updatedTimeLabel"] = "08:00"
    meta["sourceNote"] = (
        "2027-01-01 07:36~07:45 직접 점검 — 티스토리 85건(오늘 정기 발행은 발행 단계 캡차로 9일 연속 미발행) · "
        "운영 사이트 5곳(사주 오늘 자 경진일 06:21 반영 · 개발 기술 블로그 Qwen-Image-3.5 가이드 12-31 08:42 푸시) · "
        "Search Console·AdSense·GA4 조회 · 어린이집 9곳(12-31 수치 629명, 폐지 2곳 제외) · "
        "맑음·한파주의보 -13~-6℃ · 현대시티아울렛 동대문점(실내)"
    )

    # ---------- kpis ----------
    kpis = {k["id"]: k for k in data["kpis"]}
    kpis["blog"]["value"] = "85"
    kpis["blog"]["sub"] = "색인 114건 · 노출 426회 · 방문 667명(1-1 확인)"
    kpis["sites"]["sub"] = "5곳 모두 200 정상 · 사주 오늘 자 경진일 반영(06:21) · 타로 GA4 7일 활성 0명(7일째)"
    kpis["daycare"]["value"] = "9"
    kpis["daycare"]["sub"] = "명일로 7곳 · 진황도로 2곳 · 대기 629명(폐지 2곳 제외)"
    kpis["naver"]["sub"] = "12-03 확인 기준 · 조회 29일 차단"
    kpis["schedule"]["value"] = "7"
    kpis["schedule"]["sub"] = "06:29 브리핑 · 07:45 티스토리 발행 캡차(9일 연속) · 22:30 손목닥터"

    # ---------- blog ----------
    blog = data["blog"]
    blog["totalPosts"] = 85
    blog["latest"] = {
        "date": "2026-12-31T08:19:37+09:00",
        "dateLabel": "2026.12.31 08:19",
        "title": "12월 FOMC 의사록 결과: 추가 미국 금리 인상 가능성, 1월 FOMC 발표 시간(한국시간)",
        "url": "https://tokenpilot.tistory.com/89",
        "category": "미국 주식",
        "series": "별도 경로",
        "verified": "RSS 제목·발행 시각(08:19:37)·sitemap(/89, loc 98개) 확인",
    }

    stats = {s["label"]: s for s in blog["stats"]}
    stats["누적 발행"]["value"] = "85"
    stats["누적 발행"]["hint"] = (
        "2027-01-01 07:10 기준 · 12-31 08:19 별도 경로(/89)·12-30 10:03 정기 보존 원고(/88)·08:15 별도 경로(/87) 포함 · "
        "1-1 정기 실행은 발행 단계 캡차로 미발행(9일 연속)"
    )
    stats["누적 발행"]["trend"] = "up"
    stats["색인된 페이지"]["value"] = "114"
    stats["색인된 페이지"]["hint"] = "미색인 18건 · 12-28 갱신 보고서(1-1 확인)"
    stats["색인된 페이지"]["trend"] = "up"
    stats["검색 노출"]["value"] = "426"
    stats["검색 노출"]["hint"] = "최근 3개월(11/16~12/29) · 클릭 5 · CTR 1.2%"
    stats["검색 노출"]["trend"] = "up"
    stats["평균 순위"]["value"] = "12.5"
    stats["평균 순위"]["hint"] = "최근 3개월 (12-31 12.5 → 12.5 유지)"
    stats["평균 순위"]["trend"] = "flat"
    stats["GA4 활성 사용자"]["value"] = "667"
    stats["GA4 활성 사용자"]["hint"] = "최근 28일(12/4~12/31) · 07:38 조회(7일 216명·조회 226회)"
    stats["GA4 활성 사용자"]["trend"] = "up"

    blog["indexing"]["indexed"] = 114
    blog["indexing"]["notIndexed"] = 18
    blog["indexing"]["reportUpdated"] = "2026-12-28"
    blog["indexing"]["previous"] = {"indexed": 111, "notIndexed": 18, "label": "12-25 보고서"}
    blog["indexing"]["reasons"] = [
        {"label": "발견됨 - 색인 안 됨", "count": 7},
        {"label": "대체 페이지(정규 태그)", "count": 6},
        {"label": "robots.txt 차단", "count": 4},
        {"label": "기타 4xx", "count": 1},
        {"label": "크롤링됨 - 색인 안 됨", "count": 0},
    ]
    blog["indexing"]["note"] = (
        "12-28 갱신 보고서 기준 색인 114건(12-25 보고 111 → +3)·미색인 18건입니다(1-1 07:44 확인, 변동 없음). "
        "미색인 사유는 발견됨-색인 안 됨 7·대체 페이지(정규 태그) 6·robots.txt 차단 4·기타 4xx 1·"
        "크롤링됨-색인 안 됨 0입니다."
    )

    sc = blog["searchConsole"]
    sc["period"] = "최근 3개월 (2026-11-16 ~ 12-29 데이터)"
    sc["clicks"] = 5
    sc["impressions"] = 426
    sc["ctr"] = "1.2%"
    sc["avgPosition"] = 12.5
    sc["topQueries"] = [
        {"query": "델 실적발표 시간", "clicks": 1, "impressions": 4},
        {"query": "델 실적발표일", "clicks": 0, "impressions": 24},
        {"query": "업비트 상장빔", "clicks": 0, "impressions": 10},
        {"query": "델 실적 발표 시간", "clicks": 0, "impressions": 6},
        {"query": "마이크론 실적 발표 시간", "clicks": 0, "impressions": 6},
        {"query": "dell 실적 발표 시간", "clicks": 0, "impressions": 5},
        {"query": "브로드컴 실적발표 시간", "clicks": 0, "impressions": 4},
        {"query": "오라클 실발 날짜", "clicks": 0, "impressions": 3},
        {"query": "브로드컴 실적 발표 시간", "clicks": 0, "impressions": 3},
        {"query": "dell 실적발표일", "clicks": 0, "impressions": 3},
    ]
    sc["note"] = (
        "1-1 07:36~07:44 조회: 최근 3개월(11/16~12/29) 노출 426·클릭 5·CTR 1.2%·평균 12.5위 — 12-31(425·5·1.2%·12.5)보다 "
        "노출 +1, 클릭·CTR·평균 순위는 변동 없습니다. 데이터 구간이 12/29까지로 하루 늘었습니다. "
        "상위 검색어는 델 실적발표 시간(클릭 1·노출 4)·델 실적발표일(노출 24)·업비트 상장빔(노출 10) 순입니다. "
        "색인은 12-28 갱신 보고서 기준 114/18로 변동 없고, sitemap 파일 loc 98개(최대 /89)이며 /90은 HTTP 404로 "
        "오늘 새 글이 게시되지 않았습니다."
    )

    ga = blog["ga4"]
    ga["property"] = "EZInvestDaily · 01-01 조회"
    ga["last28"] = {"activeUsers": 667, "views": 778, "sessions": None, "organic": None, "direct": None}
    ga["last7"] = {"activeUsers": 216, "views": 226, "sessions": None, "organic": None, "direct": None}
    ga["note"] = (
        "1-1 07:36~07:44 GA4 정상 로딩. 최근 28일(12/4~12/31) 활성 667명·신규 651·조회수 778·핵심 이벤트 0·최근 30분 활성 0 "
        "(12-31 보고 12/3~12/30 662·779 → 활성 +5·조회 -1). 최근 7일(12/25~12/31) 활성 216명·신규 211·조회수 226·최근 30분 활성 0. "
        "7일 세션 채널 Direct 196·Organic Search 25·Organic Social 1. 7일 국가 한국 42·미국 39·영국 27·독일 22·루마니아 16·"
        "네덜란드 14·폴란드 9. 7일 조회 상위: EZInvestDaily 17·트럼프 반도체 수출통제법 7·편집 원칙 7·2027년 FOMC 일정 5·"
        "SCHD 배당 5·블로그 소개 5. 28일 세션 Direct 594·Organic Search 115·Referral 15·Organic Social 9·Unassigned 1, "
        "국가 한국 183·미국 108·독일 70·영국 53·네덜란드 43·인도 39·폴란드 33. GA4–Search Console 속성 연결은 계속 미연결입니다."
    )
    ga["stale"] = False
    ga["checkedAt"] = "2027-01-01 07:38"
    ga["status"] = "정상"

    ads = blog["adsense"]
    ads["status"] = "Needs attention · Low value content"
    ads["result"] = "12-22 17:59 KST 재심사 다시 미승인 — 추가 보강·재신청 여부 성학 님 결정 대기"
    ads["days"] = 19
    ads["since"] = "2026-12-13"
    ads["adsTxt"] = "Not applicable"
    ads["updated"] = "2026-12-22 17:59"
    ads["note"] = (
        "12-13 09:28 성학 님 지시로 고정 페이지·공지를 보강하고 재심사를 요청해 'Getting ready'로 돌아갔으나, "
        "12-22 17:59 KST에 'Needs attention · Low value content'로 다시 미승인 판정됐습니다(요청 후 19일 경과, "
        "이전 신청은 25일 소요). 1-1 07:44 재확인에서도 상태·Ads.txt(Not applicable)·마지막 업데이트"
        "(12-22 17:59)가 그대로입니다. 추가 보강 후 재신청할지는 성학 님 결정이 필요합니다. 같은 계정 사이트 "
        "6곳은 상태 변동이 없습니다."
    )

    blog["recentPosts"] = [
        {
            "date": "2026.12.31",
            "title": "12월 FOMC 의사록 결과: 추가 미국 금리 인상 가능성, 1월 FOMC 발표 시간(한국시간)",
            "url": "https://tokenpilot.tistory.com/89",
            "category": "미국 주식",
            "source": "12-31 08:19 별도 경로",
        },
        {
            "date": "2026.12.30",
            "title": "비트코인 4만8천달러대로 후퇴…10년물 5.06%·7년물 입찰 5년 만에 최저 수요, 31일 FOMC 의사록",
            "url": "https://tokenpilot.tistory.com/88",
            "category": "코인 뉴스",
            "source": "12-30 10:03 정기 실행(보존 원고)",
        },
        {
            "date": "2026.12.30",
            "title": "테슬라 4분기 인도량 발표일(한국시간): 예상치 481,871대와 2026년 신기록 기준 483,901대",
            "url": "https://tokenpilot.tistory.com/87",
            "category": "미국 주식",
            "source": "12-30 08:15 별도 경로",
        },
        {
            "date": "2026.12.29",
            "title": "쿠바 공습 관련주 정리: 미국 방산주 상승분 반납, 크루즈주 하락과 환율별 수익률",
            "url": "https://tokenpilot.tistory.com/86",
            "category": "미국 주식",
            "source": "12-29 08:18 별도 경로",
        },
        {
            "date": "2026.12.28",
            "title": "트럼프 반도체 수출통제법 서명 없이 발효: 1월 1일 법률 성립과 엔비디아, 반도체주 영향 정리",
            "url": "https://tokenpilot.tistory.com/85",
            "category": "미국 주식",
            "source": "12-28 08:22 별도 경로",
        },
        {
            "date": "2026.12.27",
            "title": "이번주 미국 증시 일정 12월 28일~1월 1일 한국시간: FOMC 의사록, 반도체 수출통제법 서명 기한, 신정 휴장 총정리",
            "url": "https://tokenpilot.tistory.com/84",
            "category": "미국 주식",
            "source": "12-27 08:17 별도 경로",
        },
        {
            "date": "2026.12.26",
            "title": "2027년 FOMC 일정 한국시간 총정리: 12월 회의 없는 수정 일정·점도표·1월 금리인상 변수",
            "url": "https://tokenpilot.tistory.com/83",
            "category": "미국 주식",
            "source": "12-26 08:13 별도 경로",
        },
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
    ]

    blog["notices"] = [
        "Search Console·AdSense는 2027-01-01 07:36~07:44에 Google 계정으로 직접 확인했습니다. 티스토리 노출·클릭·평균 순위는 최근 3개월(11/16~12/29) 값이고, 색인 수치는 12-28 갱신 보고서(114/18) 기준입니다. 사이트 3곳의 노출·클릭은 최근 3개월(9/30~12/29) 값이고, 색인 수치는 12-28 갱신 보고서 기준입니다.",
        "AdSense: tokenpilot.tistory.com은 12-13 09:28 재심사 요청 후 12-22 17:59 KST에 'Needs attention · Low value content'로 다시 미승인 판정됐습니다(요청 후 19일 경과, Ads.txt Not applicable). 1-1 07:44 재확인도 변동 없음. 추가 보강·재신청 여부는 성학 님 결정이 필요합니다. 같은 계정 사이트 6곳 중 승인(Ready)된 곳은 아직 없고 naejipmaryeon.tistory.com만 'Getting ready'입니다.",
        "GA4: 1-1 07:36~07:44 조회 — 정상 로딩. EZInvestDaily는 최근 28일(12/4~12/31) 활성 667명·조회 778회(12-31 보고 12/3~12/30 662·779 → 활성 +5·조회 -1), 7일(12/25~12/31) 활성 216명·조회 226회입니다. onulmaumtarot.kr는 28일 활성 311명·조회 660회(12-31 317·669 → 활성 -6·조회 -9)이고 7일 활성 0명·조회 0회 — 12-26~30 확인에 이어 1-1에도 0으로 일곱째 날 유입·조회가 끊긴 상태입니다(GA4 이상 감지 카드도 12-07 사용자·세션·조회 급감 표시). sajulens.kr은 12-18 PR #4로 사이트에 GA4 태그가 추가됐지만 1-1 확인에서도 이 계정의 GA4 계정·속성 어디에도 사주렌즈 웹 속성·스트림이 없어 수치가 잡히지 않습니다. pickmind.kr·amirer21.github.io·eu-spoon.vercel.app은 이 계정에 GA4 속성이 없습니다.",
        "Search Console은 onulmaumtarot.kr·sajulens.kr·pickmind.kr 3곳만 소유권이 확인돼 있고(3개월 클릭 209·노출 4,499·평균 10.9 / 20·183·19.2 / 37·102·24.1), amirer21.github.io는 속성 목록에는 있으나 1-1 조회에서도 '접근 권한 없음'이었습니다. eu-spoon.vercel.app은 속성 목록에 없습니다.",
        "누적 85건은 12-31 08:19 별도 경로(/89, 미국 주식 · 12월 FOMC 의사록 결과)까지 포함한 수입니다(게시글 85개, sitemap 최대 /89·loc 98개). 1-1 07:00 정기 실행은 카카오 간편로그인으로 캡차 없이 로그인해 원고 입력·자동저장(07:25:26)·태그까지 마쳤으나 '공개 발행' 직후 DKAPTCHA 지도 캡차(텍스트 입력형, 문제 '검단장로___')에 막혀 미발행으로 끝났습니다(9일 연속, 원고 work/2027-01-01/ 보존).",
        "sajulens.kr/fortune/daily/는 1-1 07:40 조회에서 '띠별 오늘의 운세 2027년 1월 1일 (금) — 경진(庚辰)일'로 오늘 자가 반영됐습니다. Daily fortune rebuild가 1-1 06:20:38~06:21:41 KST(run 53040182978)에 성공했고(예정 00:15보다 약 6시간 늦음), saju-web은 12-31~1-1 새 푸시 없이 마지막 푸시가 12-30 17:43(41adfd79, PR #18 질문권 셀프 환불) 그대로이며 프로덕션 배포는 12-30 17:44에 성공했습니다(12-30 하루 PR #11~#18 8건 병합: 2027 토정비결·삼재·궁합 보강, 음력 생일 오류 수정, 2027 설날 화면, 결제 재개, 내 질문권 화면). saju-web #5(환불 요청 화면)는 계속 draft 미머지입니다. onulmaumtarot.kr은 12-31~1-1 새 푸시 없이 마지막 푸시가 12-30 17:34(9a44541a)이고 열린 PR이 없습니다. amirer21.github.io는 12-31 08:42 PR #206(2b07eeb, Qwen-Image-3.5 참조 편집과 투명 PNG 가이드)이 병합돼 08:51 Pages 배포에 성공했고, 최신 글은 'Qwen-Image-3.5 공개: 참조 이미지 편집과 투명 PNG, 도입 전 확인할 제약'(2026-12-31)입니다. PickMind는 12-31 02:44 푸시(5be4dcf9, PR #4 2026 마무리 & 2027 신년 테스트) 이후 변동이 없고 홈에 2027 신년 특집 테스트(2027 새해 다짐 유형 테스트 등)가 노출됩니다. eu-spoon 마지막 푸시는 12-21 00:16 그대로입니다.",
    ]

    # ---------- websites ----------
    websites = blog["websites"]
    websites["checkedAt"] = "2027-01-01 07:40"
    websites["summary"] = {"total": 5, "online": 5, "avgMs": 272}
    websites["note"] = (
        "접속 상태·응답 속도는 2027-01-01 07:40 KST에 직접 조회한 값이고(리다이렉트 포함·1회 측정), "
        "Google 검색(Search Console)·애드센스·GA4도 같은 날 07:36~07:45에 Google 계정으로 직접 확인했습니다. "
        "노출·클릭·평균 순위는 최근 3개월(티스토리는 11/16~12/29, 사이트는 9/30~12/29 데이터) 값이고, "
        "색인 수치는 12-28 갱신 보고서 기준입니다. "
        "5곳 모두 HTTP 200으로 응답했습니다(평균 272ms). sajulens.kr의 오늘의 운세는 07:40 조회에서 "
        "'2027년 1월 1일 (금) 경진(庚辰)일'로 반영됐습니다 — Daily fortune rebuild가 1-1 06:20:38~06:21:41 KST"
        "(run 53040182978)에 성공했습니다(예정 00:15보다 약 6시간 늦음). "
        "saju-web은 12-31~1-1 새 푸시 없이 마지막 푸시가 12-30 17:43(PR #18 질문권 셀프 환불, 41adfd79)이고 "
        "열린 PR #5(환불 요청 화면)만 draft로 남아 있습니다. onulmaumtarot.kr은 12-31~1-1 새 푸시 없이 "
        "마지막 푸시가 12-30 17:34(9a44541a)이고 열린 PR이 없습니다. "
        "amirer21.github.io는 12-31 08:42 PR #206(2b07eeb) 병합 후 08:51 Pages 배포에 성공했고, 최신 글은 "
        "'Qwen-Image-3.5 공개: 참조 이미지 편집과 투명 PNG, 도입 전 확인할 제약'(2026-12-31 발행)입니다. "
        "PickMind는 12-31 02:44 푸시(5be4dcf9) 이후 변동이 없고 홈에 2027 신년 특집 테스트가 노출됩니다. "
        "eu-spoon 마지막 푸시는 12-21 00:16 그대로입니다. "
        "onulmaumtarot.kr 209클릭·4,499노출·4.6%·10.9위(207·4,443·4.7%·11.0위에서 클릭 +2·노출 +56·평균 0.1위 개선), "
        "색인 131/미색인 118(리디렉션 75·발견됨 23·크롤링됨 19·404 1, 12-28 보고서), "
        "sajulens.kr 20·183·10.9%·19.2위(20·182·11.0%·19.3위에서 노출 +1·평균 0.1위 개선), "
        "색인 28/39(noindex 21·redirect 10·canonical 2·crawled 1·discovered 5), "
        "pickmind.kr 37·102·36.3%·24.1위(변동 없음), 색인 6/2입니다. "
        "onulmaumtarot.kr GA4는 28일 311명·660회로 줄고 7일 활성 0명·조회 0회가 12-26~30 확인에 이어 1-1에도 "
        "이어졌습니다(일곱째 날)."
    )

    sites = {s["id"]: s for s in websites["sites"]}

    am = sites["amirer21"]
    am["status"] = 200
    am["ms"] = 197
    am["content"] = {
        "label": "최신 글",
        "title": "Qwen-Image-3.5 공개: 참조 이미지 편집과 투명 PNG, 도입 전 확인할 제약",
        "meta": "2026-12-31 08:39 발행 · 08:42 푸시 · Pages 배포 08:51 성공",
        "url": "https://amirer21.github.io/ko/2026/ai/qwen-image-3-5-editing-rgba-guide/",
    }
    am["github"] = {
        "push": "2026-12-31 08:42",
        "commit": "docs: Qwen-Image-3.5 참조 편집과 투명 PNG 가이드 (#206) — 2b07eeb",
        "ci": "Pages 배포 성공",
        "ciTone": "green",
        "ciAt": "2026-12-31 08:51",
    }
    am["searchConsole"] = {
        "registered": False,
        "status": "미등록",
        "note": "속성은 목록에 있으나 1-1 조회에서도 '접근 권한 없음'(소유권 미인증)",
    }
    am["analytics"]["note"] = "이 사이트용 GA4 속성 없음(별도 계정 amirer21_github.io에는 '오늘의 마음 타로' 속성만 있음)"

    eu = sites["euspoon"]
    eu["status"] = 200
    eu["ms"] = 87
    eu["content"]["meta"] = "2027-01-01 07:40 확인 · 마지막 푸시 12-21 00:16"
    eu["github"] = {
        "push": "2026-12-21 00:16",
        "commit": "feat: manage and persist ingredient records",
        "ci": "Vercel 자동 배포",
        "ciTone": "slate",
        "ciAt": None,
    }

    ta = sites["tarot"]
    ta["status"] = 200
    ta["ms"] = 396
    ta["content"] = {
        "label": "콘텐츠",
        "title": "무료 연애 타로·오늘의 타로 메인 화면과 2027 신년 타로·2027 신년 목표·2027 연애운 3카드 리딩 노출",
        "meta": "2027-01-01 07:40 확인 · 마지막 푸시 12-30 17:34(12-31~1-1 새 푸시 없음)",
        "url": "https://www.onulmaumtarot.kr/",
    }
    ta["github"] = {
        "push": "2026-12-30 17:34",
        "commit": "PR #20 내 이용권에서 셀프 환불과 PortOne 콘솔 환불 자동 반영 (9a44541a) — 12-30 하루 PR #10~#20 11건 병합(2027 연애운 3카드 리딩·홈 첫 화면 정리·공유 페이지·이용권·셀프 환불), 12-31~1-1 변동 없음 · 열린 PR 없음",
        "ci": "Vercel 자동 배포",
        "ciTone": "slate",
        "ciAt": None,
    }
    ta["searchConsole"] = {
        "registered": True,
        "property": "onulmaumtarot.kr",
        "period": "2026-09-30~12-29",
        "clicks": 209,
        "impressions": 4499,
        "ctr": "4.6%",
        "avgPosition": 10.9,
        "indexed": 131,
        "notIndexed": 118,
        "indexUpdated": "2026-12-28",
    }
    ta["analytics"] = {
        "status": "ok",
        "property": "maum-tarot",
        "activeUsers28d": 311,
        "activeUsers7d": 0,
        "views28d": 660,
        "views7d": 0,
        "views28dShort": False,
        "note": (
            "1-1 07:39 조회 — 최근 28일(12/4~12/31) 활성 311명·조회 660회(12-31 317·669 → 활성 -6·조회 -9), "
            "7일(12/25~12/31) 활성 0명·조회 0회 — 12-26~30 확인에 이어 일곱째 날 0입니다. 이벤트 약 2.5K·최근 30분 활성 0. "
            "세션 Direct 207·Organic Search 104·AI Assistant 11·Organic Social 6. "
            "GA4 이상 감지 카드는 12-07 사용자·세션·조회 급감을 표시합니다."
        ),
        "asOf": "2027-01-01 07:39 조회",
    }

    sa = sites["sajulens"]
    sa["status"] = 200
    sa["ms"] = 342
    sa["content"] = {
        "label": "운세",
        "title": "띠별 오늘의 운세 2027년 1월 1일 (금) — 경진(庚辰)일",
        "meta": "07:40 확인 · Daily fortune rebuild 01-01 06:20~06:21 성공(run 53040182978) — 오늘 자 반영",
        "url": "https://sajulens.kr/fortune/daily/",
    }
    sa["github"] = {
        "push": "2026-12-30 17:43",
        "commit": "PR #18 질문권 셀프 환불 (41adfd79) — 프로덕션 배포 12-30 17:44 성공 (12-30 하루 PR #11~#18 8건 병합: 2027 토정비결·삼재·궁합 보강, 음력 생일 오류 수정, 2027 설날 화면, 결제 재개·D1 이전, pnpm 고정, 내 질문권 화면) · 12-31~1-1 새 푸시 없음 · 열린 PR #5(환불 요청 화면)는 draft 미머지",
        "ci": "Daily fortune rebuild 성공",
        "ciTone": "green",
        "ciAt": "2027-01-01 06:21",
    }
    sa["searchConsole"] = {
        "registered": True,
        "property": "sajulens.kr",
        "period": "2026-09-30~12-29",
        "clicks": 20,
        "impressions": 183,
        "ctr": "10.9%",
        "avgPosition": 19.2,
        "indexed": 28,
        "notIndexed": 39,
        "indexUpdated": "2026-12-28",
    }
    sa["analytics"] = {
        "status": "미연결",
        "note": "12-18 23:22 PR #4로 GA4 측정 태그가 사이트에 붙었지만(1-1 확인), 이 계정의 GA4 계정·속성 어디에도 사주렌즈 웹 속성·스트림이 없어 수치가 잡히지 않습니다.",
    }

    pi = sites["pickmind"]
    pi["status"] = 200
    pi["ms"] = 337
    pi["content"] = {
        "label": "콘텐츠",
        "title": "2026 마무리 & 2027 신년 특집 테스트 모음 — 2027 새해 다짐 유형 테스트 등 신년 테스트 페이지 노출",
        "meta": "2027-01-01 07:40 확인 · 마지막 푸시 12-31 02:44(PR #4 2026 마무리·2027 신년 테스트 3종) · 12-31~1-1 추가 변동 없음",
        "url": "https://pickmind.kr/",
    }
    pi["github"] = {
        "push": "2026-12-31 02:44",
        "commit": "PR #4 2026 마무리 & 2027 정미년 신년 심리테스트 추가 (cd5e0260) + 배포 트리거 5be4dcf9 — /new-year-2027-test/·/test/t53/~/test/t56/ 200",
        "ci": "정적 배포(12-31 02:44 푸시 후 홈 노출 확인)",
        "ciTone": "green",
        "ciAt": "2026-12-31 02:44",
    }
    pi["searchConsole"] = {
        "registered": True,
        "property": "pickmind.kr",
        "period": "2026-09-30~12-29",
        "clicks": 37,
        "impressions": 102,
        "ctr": "36.3%",
        "avgPosition": 24.1,
        "indexed": 6,
        "notIndexed": 2,
        "indexUpdated": "2026-12-28",
    }

    # ---------- daycare ----------
    dc = data["daycare"]
    dc["checkedAt"] = "2026-12-31 11:35"
    dc["comparedTo"] = "2026-12-30"
    dc["summary"]["total"] = 9
    dc["summary"]["myeongil"] = 7
    dc["summary"]["jinhwang"] = 2
    dc["summary"]["waitingTotal"] = 629
    dc["summary"]["note"] = (
        "0세반 정원에 여유가 있는 곳 6곳: 행복한(5자리, 단 전체 16/16 만실), 길동새순(5자리, 0세반 9/4), "
        "구립둔촌·이루니키즈(각 2), 엔젤·구립둔촌푸르지오(각 1). 12-31 점검은 정보공시에서 폐지가 완료된 "
        "2곳(아기랑놀이랑·이큐)을 제외한 조회 9곳 기준 대기 합계 629명"
        "(같은 9곳 전일 630 → ▼1: 구립둔촌 207→208·이루니키즈 81→82, 엔젤 35→33·행복한 15→14)."
    )
    waiting = {
        "엔젤어린이집": (33, -2),
        "구립둔촌어린이집": (208, 1),
        "사랑어린이집": (82, 0),
        "행복한어린이집": (14, -1),
        "예맘어린이집": (39, 0),
        "구립둔촌푸르지오어린이집": (89, 0),
        "길동새순어린이집": (18, 0),
        "구립길동어린이집": (64, 0),
        "이루니키즈어린이집": (82, 1),
    }
    enrolled = {
        "길동새순어린이집": (17, 4),
    }
    keep = []
    for c in dc["centers"]:
        if c["name"] in waiting:
            w, ch = waiting[c["name"]]
            c["total"]["waiting"] = w
            c["total"]["change"] = ch
            if c["name"] in enrolled:
                enr, zero_enr = enrolled[c["name"]]
                c["total"]["enrolled"] = enr
                c["zero"]["enrolled"] = zero_enr
            keep.append(c)
    dc["centers"] = keep
    dc["note"] = (
        "12-31 11:35 점검(목요일)이 마지막 확인분입니다(오늘 1-1 11:30 회차는 실행 전). "
        "아이사랑 입소대기 신청 페이지의 지역 선택 위젯이 정상 작동해 서울특별시>강동구>명일로·진황도로로 직접 조회했고, "
        "명일로 소재의 아기랑놀이랑·이큐 2곳은 정보공개포털 공시에서 '폐지된 시설'로 확인돼 아이사랑 입소대기 검색에서 빠져 "
        "조회는 9곳(명일로 7·진황도로 2)입니다. 정원·현원·대기·신학기 모집 인원을 12-31 값으로 확인했습니다. "
        "현원 변동은 길동새순어린이집 한 곳으로 19→17(▼2), 정보공시로 확인한 만0세반이 9/6 → 9/4(▼2, 3개 반)로 줄어 "
        "감소분 전부가 만0세반에서 나왔습니다(0세반 여유 5자리). 나머지 8곳은 현원 변동이 없어 기존 공시 수치를 유지했습니다 "
        "(엔젤 6/5·구립둔촌 6/4·사랑 9/9 만실·행복한 15/10·예맘 12/12 만실·둔촌푸르지오 6/5·구립길동 6/6 만실·이루니키즈 6/4). "
        "대기 변동은 구립둔촌 207→208(▲1)·이루니키즈 81→82(▲1), 엔젤 35→33(▼2)·행복한 15→14(▼1)로 "
        "조회 9곳 합계 630→629(▼1)입니다. 신학기 모집 인원은 9곳 모두 변동 없습니다"
        "(엔젤 0·구립둔촌 20·사랑 41·행복한 0·예맘 30·둔촌푸르지오 12·길동새순 0·구립길동 14·이루니키즈 0). "
        "행복한어린이집은 전체 16/16 만실 유지(0세반 15/10)입니다. 마이룸 등록 아동 0명·대기 신청 0건은 변동 없습니다. "
        "대기 인원은 전체 연령 합산입니다."
    )

    # ---------- naver ----------
    nv = data["naver"]
    nv["lastChecked"] = "2026-12-03 19:01"
    nv["nextCheck"] = "오늘 19:00 회차 — 네이버 로그인이 막혀 있으면 다시 조회하지 못합니다"
    nv["blocked"]["days"] = 29
    nv["blocked"]["message"] = (
        "네이버 로그인 세션이 풀린 뒤 12-04부터 29일째 주문·리뷰 조회를 못 하고 있습니다. "
        "12-23 23:26 성학 님께서 영수증 보안 확인(해삼)을 마치셨고 12-28 19:35에는 요청으로 QR 코드 로그인을 새로 띄워 드렸으나"
        "(확인 숫자 62), 로그인 완료는 확인되지 않았습니다. 시간 되실 때 말씀해 주시면 QR 코드를 다시 띄워 드리고, "
        "로그인되면 밀린 내역을 바로 확인합니다."
    )
    nv["note"] = (
        "포인트 기준: 구매 3,000원 이상은 텍스트 리뷰 50원, 사진·동영상 리뷰 150원. 3,000원 미만 주문은 적립 안내가 없습니다. "
        "12-31 19:01 점검도 로그인 만료로 조회하지 못했고(QR 코드 미스캔), 12-28 19:35 성학 님 '다시 열어줘' 요청으로 QR 코드"
        "(확인 숫자 62, 유효시간 약 3분)를 새로 띄웠으나 스캔 완료가 확인되지 않았습니다(마지막 성공 확인 12-03 19:01)."
    )

    # ---------- health ----------
    h = data["health"]
    h["date"] = "2027-01-01"
    h["dateLabel"] = "2027년 1월 1일 (금)"
    h["weather"] = {
        "place": "서울 강동구",
        "low": "-13℃",
        "high": "-6℃",
        "apparent": "-22℃ (현재 -12℃, 체감 -22℃, 06:21)",
        "precip": "강수확률 0% (맑음, 한파주의보)",
        "sunrise": "07:45",
        "sunset": "17:23",
        "summary": "맑음·한파주의보, -13~-6℃ · 체감 -22℃ · 대기질 보통(PM2.5 좋음)",
        "dust": {
            "level": "보통",
            "pm10": 32,
            "pm25": 10,
            "measuredAt": "00시 강동구 측정소(천호1동 주민센터, 관측값 지연)",
            "outlook": "강동구 측정소(1.8km, 천호1동 주민센터) 00시 관측 PM10 32·PM2.5 10㎍/㎥로 PM10 '보통'(1시간·24시간 예측 모두 보통), PM2.5 '좋음'(1시간)·24시간 예측 '보통'입니다. 관측 시각이 00:00으로 지연(stale)된 값입니다.",
        },
        "advice": "현재(06:21) 맑음 -12℃·체감 -22℃, 오늘 최저 -13℃·최고 -6℃, 강수확률 0%인 한파 속 맑은 날입니다. 기상청은 1-1 06:00 발표(08:00 이후 적용)에 서울 한파주의보를 유지했고(12-31 21:00 발효), 서울에 강풍·대설 특보는 없습니다. 시간대별로 13~17시가 -7~-6℃로 가장 덜 춥지만 체감은 여전히 영하권이니 패딩·장갑·목도리로 단단히 감고 나가세요. 내일(1/2) 맑음 -10℃/-4℃, 모레(1/3) -12℃/-1℃ 눈발 31%입니다.",
    }
    h["course"] = {
        "name": "현대시티아울렛 동대문점 실내 쇼핑몰 산책 코스",
        "subtitle": "집 → 5호선 둔촌동역 1번 출입구 → 동대문역사문화공원역 → 도보 약 6~9분 → 현대시티아울렛 동대문점(B2~10F)",
        "steps": 8000,
        "distance": "약 5~6km ≒ 약 6,500~8,000보(추정) · 지하철 구간 도보 왕복 약 1.8km(약 2,400보) + 매장 B2~10F 12개 층 약 3~4km(4,000~5,500보) (보폭·동선 가정, 실측 아님)",
        "open": "1월 1일 금요일 10:30~21:30 정상영업(공식 공지) · 입장료 없음 · 지점 페이지 상단 표기 10:30~21:00과 공지·주말(금~일) 시간표 10:30~21:30이 달라 공지 기준으로 표시",
        "access": "집(서울 강동구)→둔촌동역 1번 출입구 도보 506m·8분 → 5호선 방화 방면 13정거장 26분 → 동대문역사문화공원역 하차 → 도보 약 348m·6분(Google)·14번 출구 기준 약 0.6km·9분(Kakao) → 아울렛 (총 약 47분·15.7km, Google Maps 10:00 출발 기준) · 운임 미확인",
        "highlights": [
            "현대백화점 공식 지점 페이지(현대아울렛 동대문점)를 브라우저로 직접 열람해 '1.1(금) 정상영업 안내' 공지와 '영업시간 안내 10:30~21:30'을 확인했습니다(서울 중구 장충단로13길 20). 동대문패션타운관광특구 공지(2026-12-18)도 '현대아울렛 동대문점 — 신정: 1월 1일 정상영업'이며 휴무일은 설·추석 당일뿐입니다. 참고로 현대백화점 전점(천호점 포함)·신세계백화점·롯데백화점 23개 점포는 오늘 휴점이고 현대아울렛은 정상 영업입니다.",
            "층 구성(동대문관광특구 상가소개): B2 F&B·식당 / B1 교보문고·다이소·카페 / 1F 명품편집샵·쥬얼리·패션잡화 / 2F 올리브영·SEOUL EDITION / 3F 여성패션·구두 / 4F 영캐주얼 / 5F 스포츠·수영복 / 6F 남성패션 / 7F 골프·아웃도어 / 8F 아동유아·리빙·키즈카페 / 9F 식당가 / 10F CGV(11~13F 카페24·무신사 스튜디오, 14F~ 호텔), B3~B6 주차장.",
            "5호선 둔촌동역 1번 출입구에서 방화 방면 13정거장·26분 직행(환승 없음) 후 동대문역사문화공원역 하차, 도보 약 348m·6분(Google) 또는 14번 출구 기준 약 0.6km·9분(Kakao)으로 총 약 47분·15.7km입니다(Google Maps 10:00 출발 기준).",
            "오늘은 한파주의보·체감 -22℃로 낮 사이(13~17시, -7~-6℃)가 가장 덜 춥지만 지하철 구간 도보(약 1.8km 왕복)가 포함되니 12~15시 사이 이동을 권합니다. 전 층이 실내라 매장 사이를 오갈 때는 추위를 피할 수 있습니다.",
            "지하철 구간 도보 왕복 약 1.8km(약 2,400보)에 매장 B2~10F 12개 층을 한 바퀴씩 약 3~4km(4,000~5,500보)를 더하면 약 5~6km ≒ 약 6,500~8,000보로 추정합니다(보폭·동선 가정, 공식 수치 아님). 8,000보를 채우려면 인기 층(1~5F·B1)을 한 번 더 돌거나 10F CGV·식당가까지 오르내리면 됩니다.",
            "사진 2장(Google Maps 방문자 업로드 사진, 계절·구성은 실제와 다를 수 있음): downloads/2027-01-01-hyundai-outlet-dongdaemun-1.jpg(매장 내부), downloads/2027-01-01-hyundai-outlet-dongdaemun-2.jpg(스포츠 신발 매장 진열).",
        ],
        "mapUrl": "https://maps.google.com/?cid=8342345529755412749",
        "badge": "오늘 추천 · 실내 · 한파 피해",
    }
    h["indoor"] = {
        "name": "현대시티아울렛 동대문점 — 전 층 실내 쇼핑몰 산책(B2~10F)",
        "hours": "10:30~21:30 정상영업(1.1 금) · 입장료 없음 · 전 층 실내",
        "access": "코스와 같은 현대시티아울렛 동대문점(서울 중구 장충단로13길 20) B1~10F — B1 교보문고·다이소·카페, 1~9F 매장·식당가, 10F CGV",
        "reason": "한파주의보·체감 -22℃에 신정(1/1)이라 문 닫는 백화점(현대·신세계·롯데) 대신, 공식 페이지에서 1/1 정상영업(10:30~21:30)을 직접 확인한 실내 몰로 골랐습니다. 기존 코스와 겹치지 않고 5호선 직행으로 갈 수 있습니다.",
        "badge": "실내 산책",
        "advice": "아울렛 전체가 실내라 한파·바람을 피해 다닐 수 있습니다. 다만 지하철 구간 도보가 포함되고 12개 층을 다 돌아야 8,000보에 가까워지니, 인기 층을 한 번 더 돌거나 10F CGV·식당가까지 오르내려 보충하세요. 오늘은 체감 -22℃인 만큼 이동 시간을 짧게 잡고 12~15시 사이에 다녀오시는 것이 좋습니다.",
    }
    h["wrist"]["note"] = (
        "오늘 22:30 알림이 예정돼 있습니다. 현대시티아울렛 동대문점 실내 산책 코스는 약 6,500~8,000보 추정이라 8,000보 목표에 가깝게 채울 수 있으나, "
        "한파주의보·체감 -22℃에 지하철 구간 도보가 포함돼 있으니 단단히 입고 다녀오세요. 자정 전에 손목닥터9988에서 100p를 받아 두세요. 자정이 지나면 사라집니다."
    )
    h["note"] = (
        "날씨·대기질·특보는 2027-01-01 06:23~06:28 아침 브리핑 조회 기준입니다. 날씨 Apple Weather(특보는 기상청 발표 1-1 06:00, 08:00 이후 적용), "
        "대기질 AirKorea 강동구 측정소 00시 관측(지연). 현대시티아울렛 동대문점 정상영업·영업시간은 현대백화점 공식 지점 페이지·동대문패션타운관광특구 공지로 확인했고, "
        "접근 경로·이동 시간은 Google Maps·Kakao Map, 도보 거리·걸음수는 가정에 따른 추정치입니다."
    )

    # ---------- schedule ----------
    sch = data["schedule"]
    sch["date"] = "2027-01-01"
    items = {i["action"]: i for i in sch["items"]}
    b = items["☀️ 아침 브리핑"]
    b["detail"] = "날씨·대기질·오늘 일정·8천보 코스(현대시티아울렛 동대문점) 브리핑"
    b["today"] = "done"
    b["todayLabel"] = "오늘 완료"
    b["tone"] = "green"
    b["lastRun"] = "2027-01-01 06:29"

    t = items["🪙 티스토리 암호화폐 블로그 자동 운영"]
    t["detail"] = "발행 단계 DKAPTCHA 캡차로 미발행(9일 연속) — 원고는 work/2027-01-01/ 보존"
    t["today"] = "blocked"
    t["todayLabel"] = "캡차 대기"
    t["tone"] = "amber"
    t["lastRun"] = "2027-01-01 07:45"

    d = items["🖥️ 비서실 대시보드 일일 갱신"]
    d["detail"] = "사이트 5곳·블로그·어린이집·날씨 최신화 후 GitHub Pages 배포"
    d["today"] = "done"
    d["todayLabel"] = "오늘 완료"
    d["tone"] = "green"
    d["lastRun"] = "2027-01-01 08:00"

    k = items["🏫 명일로 어린이집 대기 현황 점검"]
    k["today"] = "upcoming"
    k["todayLabel"] = "11:30 예정"
    k["tone"] = "cyan"
    k["lastRun"] = "2026-12-31 11:35"

    n = items["🛍️ 네이버 주문 점검"]
    n["detail"] = "네이버 로그인 차단으로 12-04부터 조회 못 함(29일째) · 12-31 19:01 점검도 미조회"
    n["today"] = "blocked"
    n["todayLabel"] = "조회 차단"
    n["tone"] = "amber"
    n["lastRun"] = "2026-12-31 19:01"

    w = items["🏃 손목닥터9988 포인트 적립 알림"]
    w["today"] = "upcoming"
    w["todayLabel"] = "22:30 예정"
    w["tone"] = "cyan"
    w["lastRun"] = "2026-12-31 22:31"

    skt = items["📱 SKT VIP PICK·리필쿠폰 점검"]
    skt["detail"] = (
        "매달 25일 10:00 정기 점검 등록(첫 실행 2027-01-25 10:00) — 이번 달 VIP PICK 미사용·리필 쿠폰 만료 알림. "
        "12월분(12-31 마감)은 12-30 확인 완료"
    )

    # ---------- tasks ----------
    tasks = {t["id"]: t for t in data["tasks"]}
    tasks["adsense-review"]["title"] = "AdSense 재심사 미승인 — 보강·재신청 결정 대기"
    tasks["adsense-review"]["status"] = "결정 대기"
    tasks["adsense-review"]["tone"] = "amber"
    tasks["adsense-review"]["detail"] = (
        "12-13 09:28 고정 페이지·공지 보강 후 재심사 요청 → 12-22 17:59 KST 'Needs attention · Low value content'로 "
        "다시 미승인 판정(요청 후 19일 경과, Ads.txt Not applicable). 1-1 07:44 확인도 변동 없음. 추가 보강 후 재신청할지 성학 님 결정이 필요합니다."
    )
    tasks["tistory-publish-captcha"] = {
        "id": "tistory-publish-captcha",
        "title": "티스토리 01-01 글 발행 단계 DKAPTCHA 캡차 (9일 연속)",
        "tone": "amber",
        "tab": "blog",
        "due": "2027-01-01",
        "status": "대기",
        "detail": (
            "1-1 07:00 정기 실행은 카카오 간편로그인 클릭 한 번으로 캡차 없이 로그인해 에디터 입력(H2 8·표 2·li 22·a 16, 본문 3,069자)·"
            "자동저장(07:25:26)·태그 8개까지 마친 뒤 '공개 발행' 직후 DKAPTCHA 지도 캡차(텍스트 입력형, 문제 '검단장로___')가 떠 "
            "미발행으로 끝났습니다(원고 work/2027-01-01/ 보존, 제목 '비트코인 4만9천달러대로 새해…5만1,725달러 랠리 반납, 2026년 -43%·2027년 1월 전망'). "
            "12-24~31에 이어 9일 연속이며, 07:26~07:36 10분 핸드오버 대기는 답이 없어 미발행으로 마무리했습니다. 지금은 열린 캡차 화면이 없습니다."
        ),
    }
    tasks["naver-security"]["title"] = "네이버 로그인 차단 — QR 코드 로그인 대기"
    tasks["naver-security"]["detail"] = (
        "12-04부터 29일째 19:00 주문·리뷰 점검이 멈춰 있습니다(12-31 19:01 점검도 로그인 만료로 미조회). "
        "12-23 23:26 영수증 보안 확인(해삼)은 통과했고 12-28 19:35 요청으로 QR 코드 로그인을 새로 띄워 드렸으나"
        "(확인 숫자 62) 스캔 완료가 확인되지 않았습니다. 시간 되실 때 다시 말씀해 주시면 QR 코드를 새로 띄워 드리고, "
        "로그인되면 밀린 내역을 바로 확인합니다."
    )
    tasks["ga4-sc"]["detail"] = (
        "GA4 보고서는 1-1에도 정상 로딩됐지만, Search Console 연결 권장 카드는 "
        "EZInvestDaily·maum-tarot 두 속성에 계속 미연결로 떠 있습니다."
    )
    tasks["amirer-sc"]["detail"] = (
        "속성은 Search Console 목록에 있지만 1-1 조회에서도 '접근 권한 없음'이라 검색 성과가 잡히지 않습니다(HTML 파일 인증 방식)."
    )
    tasks["sajulens-ga4"]["detail"] = (
        "12-18 23:22 saju-web PR #4 머지로 sajulens.kr 페이지에 GA4 측정 태그가 붙었지만, "
        "1-1 확인에서도 이 Google 계정의 GA4 계정·속성 어디에도 사주렌즈 웹 속성·스트림이 보이지 않아 수치가 잡히지 않습니다. "
        "측정 ID가 어느 계정 속성인지 확인이 필요합니다."
    )
    tasks["pickmind-ads"]["detail"] = (
        "pickmind.kr·onulmaumtarot.kr·sajulens.kr·babyready.kr 4곳이 'Needs attention · Low value content'"
        "(Ads.txt Not found), tokenpilot.tistory.com도 12-22 17:59 재심사 미승인으로 'Needs attention · Low value content'고, "
        "naejipmaryeon.tistory.com만 'Getting ready'입니다(1-1 07:44 확인 변동 없음)."
    )
    data["tasks"] = [tasks[k] for k in [
        "adsense-review", "tistory-publish-captcha", "naver-security", "child-register", "review-mega",
        "ga4-sc", "amirer-sc", "sajulens-ga4", "pickmind-ads",
    ]]

    # ---------- links ----------
    for link in data["links"]:
        if link["label"] == "국립현대미술관 서울 산책":
            link["icon"] = "🛍️"
            link["label"] = "현대시티아울렛 동대문점 산책"
            link["sub"] = "오늘 걷기 코스 · 지도"
            link["url"] = "https://maps.google.com/?cid=8342345529755412749"

    # ---------- footer ----------
    data["footer"]["nextUpdates"] = [
        {"time": "오늘 11:30", "label": "어린이집 대기 현황 점검"},
        {"time": "오늘 19:00", "label": "네이버 주문·리뷰 점검(로그인 차단)"},
        {"time": "오늘 22:30", "label": "손목닥터9988 포인트 알림"},
        {"time": "내일 06:23", "label": "아침 브리핑"},
        {"time": "내일 07:00", "label": "티스토리 블로그 자동 발행"},
        {"time": "1월 25일 10:00", "label": "SKT VIP PICK·리필쿠폰 점검(첫 실행)"},
    ]

    SRC.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("dashboard.json 갱신 완료 (2027-01-01)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
