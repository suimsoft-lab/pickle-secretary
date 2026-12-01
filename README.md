# 성학 님의 AI 비서실 · 피클

매일 도는 정기 액션의 결과를 한 화면에서 보는 **정적 웹 대시보드**입니다.
서버도 빌드도 필요 없고, `data/dashboard.json` 한 파일만 갱신하면 화면 내용이 바뀝니다.
GitHub Pages 같은 정적 호스팅에 그대로 올릴 수 있습니다.

- 블로그: `tokenpilot.tistory.com` (EZInvestDaily) 발행·색인·검색 성과·GA4·AdSense
- 어린이집: 강동구 명일로·진황도로 인근 11곳의 정원·현원·대기·0세반 (검색·지역 필터·정렬)
- 네이버: 포인트 잔액, 구매확정 대기, 작성 가능한 리뷰와 기한
- 브리핑·건강: 오늘 날씨·미세먼지, 8,000보 코스, 손목닥터9988 알림
- 할 일 & 스케줄: 결정을 기다리는 안건과 매일 정기 스케줄 5종

## 파일 구조

```
secretary-dashboard/
├── index.html              화면 골격 (헤더·탭·섹션·푸터)
├── styles.css              디자인 (딥 네이비 다크 기본 / 라이트 테마)
├── app.js                  데이터 로드·렌더링·필터·정렬·테마 토글
├── data/
│   ├── dashboard.json      ← 유일한 데이터 원본 (정기 액션이 여기를 갱신)
│   └── fallback.js         dashboard.json과 같은 내용의 스냅샷 (자동 생성)
├── tools/
│   └── sync_fallback.py    dashboard.json → fallback.js 동기화 스크립트
└── README.md
```

### 왜 fallback.js가 있나요

`app.js`는 먼저 `fetch('./data/dashboard.json')`을 시도합니다. GitHub Pages처럼
http(s)로 열면 이 요청이 성공합니다. 그런데 `index.html`을 파일 탐색기에서 더블클릭해
`file://`로 열면 브라우저가 `fetch`를 막기 때문에 화면이 비어 버립니다.
그래서 같은 스냅샷을 `data/fallback.js`에 `window.DASHBOARD_DATA = {...}` 형태로 두고,
`index.html`이 일반 `<script>`로 먼저 읽습니다. fetch가 실패하면 이 값으로 그립니다.
(이때 화면 상단에 "내장 스냅샷을 표시합니다" 안내가 한 줄 나옵니다.)

## 데이터 갱신 방법

정기 액션(예: 티스토리 블로그, 어린이집 대기 점검, 네이버 주문 점검, 아침 브리핑)의 실행이
끝나면 `data/dashboard.json`의 해당 부분만 고치고 아래 순서로 반영합니다.

1. `data/dashboard.json` 수정
   - `meta.updatedAt`(ISO 8601, `+09:00`)과 `meta.updatedDateLabel`·`meta.updatedTimeLabel`을 갱신
   - 바뀐 섹션의 숫자·문구 갱신 (`blog`, `daycare`, `naver`, `health`, `schedule`, `tasks`)
2. 스냅샷 동기화

   ```bash
   python3 tools/sync_fallback.py
   ```

   (Node.js가 있으면 `python3` 대신 아무 스크립트로 같은 일을 해도 됩니다.
   JSON을 그대로 `window.DASHBOARD_DATA = ` 뒤에 붙이면 됩니다.)
3. 검증

   ```bash
   python3 -m json.tool data/dashboard.json > /dev/null && echo "JSON OK"
   ```

4. 커밋·푸시

   ```bash
   git add -A && git commit -m "data: 2026-12-01 정기 점검 반영" && git push
   ```

GitHub Pages는 `main` 브랜치 루트(`/`)를 배포하므로, 푸시 후 30~60초면 실제 사이트에 반영됩니다.

### 데이터 형식 요약

| 키 | 내용 |
| --- | --- |
| `meta` | 제목, 마지막 업데이트 시각, 기준 메모 |
| `kpis` | 상단 요약 카드 4개 (`value`, `unit`, `sub`, `tab`) |
| `blog` | 최근 발행, 통계, 색인, Search Console, GA4, AdSense, 최근 글, 참고 |
| `daycare` | 계정 상태, 추적 지점(`centers[]`), 비고 |
| `naver` | 포인트, 구매확정 대기, 리뷰(`deadline`은 `YYYY-MM-DD`), 적립 기록 |
| `health` | 날씨·미세먼지, 걷기 코스, 실내 대안, 손목닥터9988 |
| `schedule` | 정기 액션 5종 (`today`: `done` / `upcoming`) |
| `tasks` | 결정 대기 안건과 상태 배지 (`tone`: green·amber·red·blue·slate) |
| `links` | 외부 바로가기 버튼 |

`daycare.centers[]`의 각 항목은 아래 형태입니다.

```json
{
  "name": "엔젤어린이집",
  "type": "가정",
  "road": "명일로",
  "address": "명일로",
  "walkLabel": "도보 1분",
  "walkMin": 1,
  "zero": { "capacity": 6, "enrolled": 5, "classes": 2 },
  "total": { "capacity": 16, "enrolled": 16, "waiting": 33, "change": -1, "newSemester": 0 }
}
```

- `zero`가 `null`이면 표에 "미공시"로 표시됩니다.
- `total.change`는 전일 대비 증감(양수 ▲, 음수 ▼, 0 은 –)입니다.
- `walkMin`은 "도보 가까운 순" 정렬에 쓰이고, `null`이면 맨 뒤로 갑니다.

## 화면 기능

- **테마**: 우측 상단 토글로 다크(기본)·라이트 전환, 선택은 `localStorage`
  (`pickle-dashboard-theme`)에 저장됩니다. 첫 페인트 전에 테마를 정해 깜빡임이 없습니다.
- **탭**: 전체 보기 / 블로그 / 어린이집 / 네이버 / 브리핑·건강 / 할 일 & 스케줄.
  주소 뒤에 `#blog`처럼 해시를 붙이면 그 탭으로 바로 열립니다.
- **KPI 카드**: 누르면 해당 탭으로 이동합니다.
- **어린이집**: 이름·주소 검색, 전체/명일로/진황도로 필터, 정렬(대기 적은 순·많은 순,
  도보 가까운 순, 정원 큰 순, 이름 순). 좁은 화면에서는 표가 카드형으로 바뀝니다.
- **리뷰 기한**: `deadline`을 오늘 날짜와 비교해 `D-6` 같은 배지를 계산합니다.
  날짜가 지나면 "기한 N일 지남"으로 바뀝니다.
- **반응형**: 안드로이드 폰(≈360px)부터 데스크톱까지 확인했습니다.

## 배포 (GitHub Pages)

1. 저장소 루트에 이 폴더의 파일을 올립니다. (폴더째 올릴 경우 Pages 소스 경로를 조정)
2. Settings → Pages → Source: `Deploy from a branch`, Branch: `main` / `/ (root)`
3. 잠시 뒤 `https://<계정>.github.io/<저장소>/` 에서 열립니다.

모든 경로가 상대 경로(`./styles.css`, `./app.js`, `./data/dashboard.json`)라서
저장소 이름이 무엇이든, 하위 경로에 배포해도 깨지지 않습니다.

## 공개 범위 주의

이 대시보드는 공개 저장소에 올릴 수 있도록 **개인 식별 정보를 넣지 않는 것**을 원칙으로 합니다.

- 넣지 않습니다: 집 상세 주소, 전화번호, 이메일, 로그인 아이디, 주민·계정 식별자, 계정 소유자 실명
- 넣습니다: "성학 님", "서울 강동구" 수준의 표기, 공개된 어린이집 이름, 공개 통계 수치
- 정기 액션이 데이터를 갱신할 때도 같은 기준을 지켜 주세요.
