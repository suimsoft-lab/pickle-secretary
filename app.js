/* ==========================================================================
   성학 님의 AI 비서실 — app.js
   데이터: ./data/dashboard.json (실패 시 data/fallback.js 의 window.DASHBOARD_DATA)
   의존성 없음 · 모듈 없음 · GitHub Pages 상대 경로 대응
   ========================================================================== */
(function () {
  "use strict";

  var THEME_KEY = "pickle-dashboard-theme";
  var TABS = [
    { id: "all", icon: "🗂️", label: "전체 보기" },
    { id: "blog", icon: "🪙", label: "블로그" },
    { id: "daycare", icon: "🏫", label: "어린이집" },
    { id: "naver", icon: "🛍️", label: "네이버" },
    { id: "health", icon: "🚶", label: "브리핑·건강" },
    { id: "tasks", icon: "📌", label: "할 일 & 스케줄" }
  ];
  var SORTS = [
    { id: "waiting-asc", label: "대기 적은 순" },
    { id: "waiting-desc", label: "대기 많은 순" },
    { id: "walk-asc", label: "도보 가까운 순" },
    { id: "capacity-desc", label: "정원 큰 순" },
    { id: "name", label: "이름 순" }
  ];

  var state = { tab: "all", road: "all", sort: "waiting-asc", query: "" };
  var DATA = null;

  /* ---------------------------------------------------------------- 유틸 */
  function byId(id) { return document.getElementById(id); }

  function esc(value) {
    return String(value == null ? "" : value).replace(/[&<>"']/g, function (ch) {
      if (ch === "&") { return "&amp;"; }
      if (ch === "<") { return "&lt;"; }
      if (ch === ">") { return "&gt;"; }
      if (ch === '"') { return "&quot;"; }
      return "&#39;";
    });
  }

  function num(value) {
    if (typeof value !== "number" || !isFinite(value)) { return esc(value); }
    return value.toLocaleString("ko-KR");
  }

  function badge(text, tone, noDot) {
    return '<span class="badge b-' + esc(tone || "slate") + (noDot ? " no-dot" : "") + '">' + esc(text) + "</span>";
  }

  function changeText(value) {
    if (value > 0) { return { text: "▲" + value, cls: "up" }; }
    if (value < 0) { return { text: "▼" + Math.abs(value), cls: "down" }; }
    return { text: "–", cls: "" };
  }

  function parseDate(value) {
    var parts = String(value || "").split("-");
    if (parts.length !== 3) { return null; }
    return new Date(Number(parts[0]), Number(parts[1]) - 1, Number(parts[2]));
  }

  function todayMidnight() {
    var now = new Date();
    return new Date(now.getFullYear(), now.getMonth(), now.getDate());
  }

  function dday(dateString) {
    var target = parseDate(dateString);
    if (!target) { return ""; }
    var diff = Math.round((target - todayMidnight()) / 86400000);
    if (diff === 0) { return "D-DAY"; }
    if (diff > 0) { return "D-" + diff; }
    return "기한 " + Math.abs(diff) + "일 지남";
  }

  function ddayTone(dateString) {
    var target = parseDate(dateString);
    if (!target) { return "slate"; }
    var diff = Math.round((target - todayMidnight()) / 86400000);
    if (diff < 0) { return "red"; }
    if (diff <= 2) { return "red"; }
    if (diff <= 7) { return "amber"; }
    return "slate";
  }

  /* --------------------------------------------------------------- 테마 */
  function readSavedTheme() {
    try {
      var saved = localStorage.getItem(THEME_KEY);
      if (saved === "light" || saved === "dark") { return saved; }
    } catch (err) { /* 저장소 차단 */ }
    return "dark";
  }

  function applyTheme(theme) {
    var next = theme === "light" ? "light" : "dark";
    document.documentElement.setAttribute("data-theme", next);
    var meta = document.querySelector('meta[name="theme-color"]');
    if (meta) { meta.setAttribute("content", next === "light" ? "#eef3fb" : "#080e19"); }
    var btn = byId("theme-toggle");
    if (btn) {
      var toLight = next === "dark";
      btn.setAttribute("aria-pressed", String(!toLight));
      btn.setAttribute("aria-label", toLight ? "라이트 모드로 전환" : "다크 모드로 전환");
      byId("theme-icon").textContent = toLight ? "🌙" : "☀️";
      byId("theme-label").textContent = toLight ? "다크" : "라이트";
    }
  }

  function bindThemeToggle() {
    var btn = byId("theme-toggle");
    if (!btn) { return; }
    btn.addEventListener("click", function () {
      var current = document.documentElement.getAttribute("data-theme") === "light" ? "light" : "dark";
      var next = current === "light" ? "dark" : "light";
      applyTheme(next);
      try { localStorage.setItem(THEME_KEY, next); } catch (err) { /* 무시 */ }
    });
  }

  /* ------------------------------------------------------------- 탭 이동 */
  function buildTabs() {
    var nav = byId("tabs");
    nav.innerHTML = TABS.map(function (tab) {
      return '<button class="tab" type="button" role="tab" id="tab-' + tab.id + '" data-tab="' + tab.id +
        '" aria-selected="false" aria-controls="view-' + tab.id + '">' +
        '<span class="tab-icon" aria-hidden="true">' + tab.icon + "</span>" + esc(tab.label) + "</button>";
    }).join("");

    nav.addEventListener("click", function (event) {
      var btn = event.target.closest ? event.target.closest("[data-tab]") : null;
      if (btn) { setTab(btn.getAttribute("data-tab"), true); }
    });
  }

  function setTab(tabId, pushHash) {
    if (tabId === "all" || !TABS.some(function (t) { return t.id === tabId; })) { tabId = "all"; }
    state.tab = tabId;

    TABS.forEach(function (tab) {
      var btn = byId("tab-" + tab.id);
      if (btn) { btn.setAttribute("aria-selected", String(tab.id === tabId)); }
      var section = byId("view-" + tab.id);
      if (!section) { return; }
      if (tab.id === "all") { return; }
      section.hidden = !(tabId === "all" || tabId === tab.id);
    });
    var allSections = document.querySelectorAll(".view");
    for (var i = 0; i < allSections.length; i += 1) {
      var view = allSections[i].getAttribute("data-view");
      allSections[i].hidden = !(tabId === "all" || tabId === view);
    }

    if (pushHash) {
      try {
        var url = tabId === "all" ? window.location.pathname + window.location.search : "#" + tabId;
        if (window.history && window.history.replaceState) {
          window.history.replaceState(null, "", url);
        }
      } catch (err) { /* 파일 환경 무시 */ }
      if (tabId !== "all") {
        window.scrollTo({ top: 0, behavior: "smooth" });
      }
    }
  }

  /* ----------------------------------------------------------- 데이터 로드 */
  function loadData() {
    return fetch("./data/dashboard.json", { cache: "no-store" })
      .then(function (response) {
        if (!response.ok) { throw new Error("HTTP " + response.status); }
        return response.json();
      })
      .catch(function () {
        if (window.DASHBOARD_DATA && window.DASHBOARD_DATA.meta) {
          showBanner("fetch를 쓸 수 없어 내장 스냅샷(data/fallback.js)을 표시합니다. GitHub Pages에서는 dashboard.json을 직접 읽습니다.");
          return window.DASHBOARD_DATA;
        }
        throw new Error("dashboard.json도 fallback.js도 읽지 못했습니다.");
      });
  }

  function showBanner(message) {
    var banner = byId("status-banner");
    if (!banner) { return; }
    banner.textContent = message;
    banner.hidden = false;
  }

  /* --------------------------------------------------------------- 렌더 */
  function render(data) {
    var meta = data.meta || {};
    if (meta.ownerShort) {
      byId("brand-owner").textContent = meta.ownerShort;
      document.title = meta.ownerShort + "의 AI 비서실 · " + (meta.assistant || "피클");
    }
    if (meta.assistant) { byId("brand-assistant").textContent = meta.assistant; }
    if (meta.updatedDateLabel) { byId("updated-date").textContent = meta.updatedDateLabel; }
    if (meta.updatedTimeLabel) { byId("updated-time").textContent = meta.updatedTimeLabel; }

    renderKpis(data.kpis || []);
    renderBlog(data.blog || {});
    renderDaycare(data.daycare || {});
    renderNaver(data.naver || {});
    renderHealth(data.health || {});
    renderTasks(data.tasks || [], data.schedule || {});
    renderLinks(data.links || []);
    renderFooter(data.footer || {}, meta);
  }

  function renderKpis(kpis) {
    var strip = byId("kpi-strip");
    strip.innerHTML = kpis.map(function (kpi) {
      return '<button class="kpi tone-' + esc(kpi.tone || "cyan") + '" type="button" data-goto="' + esc(kpi.tab || "all") + '">' +
        '<span class="kpi-top"><span class="kpi-icon" aria-hidden="true">' + esc(kpi.icon) + "</span>" + esc(kpi.label) + "</span>" +
        '<span class="kpi-value">' + esc(kpi.value) + "<small>" + esc(kpi.unit) + "</small></span>" +
        '<span class="kpi-sub">' + esc(kpi.sub) + "</span>" +
        "</button>";
    }).join("");

    strip.addEventListener("click", function (event) {
      var btn = event.target.closest ? event.target.closest("[data-goto]") : null;
      if (btn) { setTab(btn.getAttribute("data-goto"), true); }
    });
  }

  function statCard(item) {
    var hintClass = "";
    if (item.trend === "up") { hintClass = " up"; }
    return '<div class="stat">' +
      '<div class="stat-label">' + esc(item.label) + "</div>" +
      '<div class="stat-value">' + esc(item.value) + "<small>" + esc(item.unit || "") + "</small></div>" +
      '<div class="stat-hint' + hintClass + '">' + esc(item.hint || "") + "</div>" +
      "</div>";
  }

  /* ---------------------------------------------------------------- 블로그 */
  function renderBlog(blog) {
    var host = byId("body-blog");
    if (!blog.latest) { host.innerHTML = ""; return; }
    var latest = blog.latest;
    var indexing = blog.indexing || {};
    var sc = blog.searchConsole || {};
    var ga4 = blog.ga4 || {};
    var ads = blog.adsense || {};
    var totalIndex = (indexing.indexed || 0) + (indexing.notIndexed || 0);
    var indexPct = totalIndex > 0 ? Math.round((indexing.indexed / totalIndex) * 1000) / 10 : 0;

    var html = "";

    /* 통계 그리드 */
    html += '<div class="stat-grid">' + (blog.stats || []).map(statCard).join("") + "</div>";

    /* 최근 발행 */
    html += '<article class="card">' +
      '<div class="card-head"><h3 class="card-title">🪙 최근 발행</h3>' +
      '<span class="card-sub">' + esc(latest.dateLabel) + "</span></div>" +
      '<div class="latest-post">' +
      '<div class="latest-meta">' + badge(latest.category, "cyan") + badge(latest.series, "slate", true) +
      "<span>" + esc(blog.site ? blog.site.mode : "") + "</span></div>" +
      '<h4 class="latest-title"><a href="' + esc(latest.url) + '" target="_blank" rel="noopener">' + esc(latest.title) + "</a></h4>" +
      '<div class="latest-facts">' +
      (typeof latest.chars === "number" ? "<span>본문 <b>" + num(latest.chars) + "자</b></span>" : "") +
      "<span>누적 <b>" + num(blog.totalPosts) + "건</b></span>" +
      "<span>발행 검증: " + esc(latest.verified) + "</span>" +
      "</div></div></article>";

    /* 운영 중인 웹 · 블로그 현황 */
    if (blog.websites && (blog.websites.sites || []).length) {
      html += renderWebsites(blog.websites);
    }

    /* 색인 + 서치콘솔 */
    html += '<div class="grid-2">';
    html += '<div class="card">' +
      '<div class="card-head"><h3 class="card-title">색인 현황</h3>' +
      '<span class="card-sub">보고서 ' + esc(indexing.reportUpdated) + " 기준</span></div>" +
      '<div class="bar-stack" role="img" aria-label="색인 ' + esc(indexing.indexed) + "건, 미색인 " + esc(indexing.notIndexed) + '건">' +
      '<span class="bar-indexed" style="width:' + indexPct + '%"></span>' +
      '<span class="bar-not" style="width:' + (100 - indexPct) + '%"></span>' +
      "</div>" +
      '<div class="bar-legend">' +
      '<span><i class="i-indexed"></i>색인 <b>' + num(indexing.indexed) + "건</b></span>" +
      '<span><i class="i-not"></i>미색인 <b>' + num(indexing.notIndexed) + "건</b></span>" +
      (indexing.previous ? "<span>이전 " + esc(indexing.previous.indexed) + " / " + esc(indexing.previous.notIndexed) + "</span>" : "") +
      "</div>" +
      '<div class="reason-list">' + (indexing.reasons || []).map(function (r) {
        return '<div class="reason"><span>' + esc(r.label) + "</span><b>" + num(r.count) + "</b></div>";
      }).join("") + "</div>" +
      (indexing.note ? '<p class="card-note">' + esc(indexing.note) + "</p>" : "") +
      "</div>";

    html += '<div class="card">' +
      '<div class="card-head"><h3 class="card-title">Search Console</h3>' +
      '<span class="card-sub">' + esc(sc.period) + "</span></div>" +
      '<dl class="kv-list">' +
      '<div class="kv"><dt>클릭</dt><dd><b>' + num(sc.clicks) + "회</b></dd></div>" +
      '<div class="kv"><dt>노출</dt><dd><b>' + num(sc.impressions) + "회</b></dd></div>" +
      '<div class="kv"><dt>CTR</dt><dd><b>' + esc(sc.ctr) + "</b></dd></div>" +
      '<div class="kv"><dt>평균 순위</dt><dd><b>' + esc(sc.avgPosition) + "위</b></dd></div>" +
      "</dl>" +
      '<div class="query-table">' +
      '<div class="query-row head"><span>상위 검색어</span><span>클릭</span><span>노출</span></div>' +
      (sc.topQueries || []).map(function (q) {
        return '<div class="query-row"><span>' + esc(q.query) + "</span><span>" + num(q.clicks) + "</span><span>" + num(q.impressions) + "</span></div>";
      }).join("") +
      "</div>" +
      (sc.note ? '<p class="card-note">' + esc(sc.note) + "</p>" : "") +
      "</div>";
    html += "</div>";

    /* GA4 + AdSense */
    html += '<div class="grid-2">';
    var g28 = ga4.last28 || {};
    var g7 = ga4.last7 || {};
    var has7 = g7.activeUsers != null;

    html += '<div class="card">' +
      '<div class="card-head"><h3 class="card-title">GA4 방문</h3><span class="card-sub">' + esc(ga4.property) + "</span></div>" +
      '<div class="stat-grid">' +
      '<div class="stat"><div class="stat-label">최근 28일 활성</div><div class="stat-value">' + num(g28.activeUsers) + "<small>명</small></div>" +
      '<div class="stat-hint">조회 ' + num(g28.views) + "회" + (g28.sessions != null ? " · 세션 " + num(g28.sessions) : "") + "</div></div>" +
      (has7
        ? '<div class="stat"><div class="stat-label">최근 7일 활성</div><div class="stat-value">' + num(g7.activeUsers) + "<small>명</small></div>" +
          '<div class="stat-hint">조회 ' + num(g7.views) + "회" + (g7.sessions != null ? " · 세션 " + num(g7.sessions) : "") + "</div></div>"
        : '<div class="stat"><div class="stat-label">최근 7일</div><div class="stat-value" style="font-size:1.05rem">확인 불가</div>' +
          '<div class="stat-hint">GA4 앱 로딩 실패(12-08~)</div></div>') +
      "</div>" +
      ((g28.direct != null || g28.organic != null)
        ? '<dl class="kv-list" style="margin-top:12px">' +
          '<div class="kv"><dt>28일 유입</dt><dd>Direct <b>' + num(g28.direct) + "</b> · Organic <b>" + num(g28.organic) + "</b></dd></div>" +
          (has7 ? '<div class="kv"><dt>7일 유입</dt><dd>Direct <b>' + num(g7.direct) + "</b> · Organic <b>" + num(g7.organic) + "</b></dd></div>" : "") +
          "</dl>"
        : "") +
      (ga4.note ? '<p class="card-note">' + esc(ga4.note) + "</p>" : "") +
      "</div>";

    html += '<div class="card">' +
      '<div class="card-head"><h3 class="card-title">AdSense 심사</h3>' + badge(ads.status, "amber") + "</div>" +
      '<dl class="kv-list">' +
      '<div class="kv"><dt>사이트</dt><dd><b>' + esc(ads.site) + "</b></dd></div>" +
      (ads.result
        ? '<div class="kv"><dt>심사 결과</dt><dd><b>' + esc(ads.result) + "</b> (" + esc(ads.since) + " 신청)</dd></div>"
        : '<div class="kv"><dt>신청 후</dt><dd><b>' + num(ads.days) + "일째</b> (" + esc(ads.since) + ")</dd></div>") +
      (ads.publisherId ? '<div class="kv"><dt>게시자 ID</dt><dd><code>' + esc(ads.publisherId) + "</code></dd></div>" : "") +
      '<div class="kv"><dt>Ads.txt</dt><dd>' + esc(ads.adsTxt) + "</dd></div>" +
      '<div class="kv"><dt>상태 갱신</dt><dd>' + esc(ads.updated) + "</dd></div>" +
      "</dl>" +
      '<div class="mini-table" style="margin-top:12px">' +
      (ads.others || []).map(function (site) {
        return '<div class="mini-row"><span>' + esc(site.site) + '</span><span class="muted">' + esc(site.status) +
          "</span><span" + (site.change ? ' class="chg"' : ' class="muted"') + ">" + esc(site.adsTxt) + "</span></div>";
      }).join("") +
      "</div>" +
      (ads.note ? '<p class="card-note">' + esc(ads.note) + "</p>" : "") +
      "</div>";
    html += "</div>";

    /* 최근 글 */
    html += '<article class="card">' +
      '<div class="card-head"><h3 class="card-title">최근 글</h3>' +
      '<span class="card-sub">' + esc(blog.site ? blog.site.domain : "") + "</span></div>" +
      '<div class="post-list">' + (blog.recentPosts || []).map(function (post) {
        return '<a class="post" href="' + esc(post.url) + '" target="_blank" rel="noopener">' +
          '<span class="post-date">' + esc(post.date) + "</span>" +
          '<span class="post-title">' + esc(post.title) + "</span>" +
          '<span class="post-cat">' + esc(post.category) + "</span></a>";
      }).join("") + "</div></article>";

    /* 참고 */
    if ((blog.notices || []).length) {
      html += '<div class="card card-tight">' +
        '<div class="card-head"><h3 class="card-title">참고</h3></div>' +
        '<div class="notice-list">' + blog.notices.map(function (note) {
          return '<p class="notice">' + esc(note) + "</p>";
        }).join("") + "</div></div>";
    }

    host.innerHTML = html;
  }

  /* --------------------------------------------------- 운영 사이트 현황 */
  function siteRow(label, valueHtml) {
    return '<div class="site-row"><span class="site-label">' + esc(label) + "</span>" +
      '<span class="site-value">' + valueHtml + "</span></div>";
  }

  /* 사이트 카드 안의 Google 검색 · 방문자 · 애드센스 3열 블록 */
  function sitePerf(site) {
    var sc = site.searchConsole || {};
    var ga = site.analytics || {};
    var ads = site.adsense || {};
    var scMain, scSub, gaMain, gaSub, adsMain, adsSub;

    if (sc.registered) {
      scMain = "노출 " + num(sc.impressions) + " · 클릭 " + num(sc.clicks);
      scSub = "색인 " + num(sc.indexed) + " · 미색인 " + num(sc.notIndexed) +
        (sc.avgPosition != null ? " · 평균 " + esc(sc.avgPosition) + "위" : "");
    } else {
      scMain = '<span class="perf-off">' + esc(sc.status || "미등록") + "</span>";
      scSub = esc(sc.note || "");
    }

    if (ga.status === "ok") {
      gaMain = "28일 " + num(ga.activeUsers28d) + "명";
      gaSub = "7일 " + num(ga.activeUsers7d) + "명" +
        (ga.views28d != null ? " · 조회 " + (ga.views28dShort ? "약 " : "") + num(ga.views28d) + "회" : "");
    } else {
      gaMain = '<span class="perf-off">' + esc(ga.status || "미연결") + "</span>";
      gaSub = esc(ga.note || "");
    }

    if (ads.registered) {
      var adsStatus = ads.status || "";
      var tone = /Getting/.test(adsStatus) ? "cyan" : (/Needs attention|Requires review/.test(adsStatus) ? "amber" : "green");
      adsMain = badge(adsStatus, tone);
      adsSub = [ads.detail, ads.adsTxt ? "Ads.txt " + ads.adsTxt : ""].filter(function (v) { return v; }).join(" · ");
    } else {
      adsMain = '<span class="perf-off">' + esc(ads.status || "미등록") + "</span>";
      adsSub = esc(ads.note || "");
    }

    return '<div class="site-perf">' +
      '<div class="perf-col"><span class="perf-head">🔍 구글 검색</span>' +
      '<span class="perf-main">' + scMain + "</span>" +
      (scSub ? '<span class="perf-sub">' + scSub + "</span>" : "") + "</div>" +
      '<div class="perf-col"><span class="perf-head">👥 방문자</span>' +
      '<span class="perf-main">' + gaMain + "</span>" +
      (gaSub ? '<span class="perf-sub">' + gaSub + "</span>" : "") + "</div>" +
      '<div class="perf-col"><span class="perf-head">💰 애드센스</span>' +
      '<span class="perf-main">' + adsMain + "</span>" +
      (adsSub ? '<span class="perf-sub">' + adsSub + "</span>" : "") + "</div>" +
      "</div>";
  }

  function renderWebsites(websites) {
    var sites = websites.sites || [];
    var online = sites.filter(function (site) { return site.status === 200; }).length;
    var avg = (websites.summary && websites.summary.avgMs) || 0;
    var scOk = sites.filter(function (site) { return site.searchConsole && site.searchConsole.registered; }).length;
    var gaOk = sites.filter(function (site) { return site.analytics && site.analytics.status === "ok"; }).length;
    var adsOk = sites.filter(function (site) { return site.adsense && site.adsense.registered; }).length;

    var html = '<article class="card">' +
      '<div class="card-head"><h3 class="card-title">🌐 운영 중인 웹 · 블로그 현황</h3>' +
      '<span class="card-sub">확인 ' + esc(websites.checkedAt) + "</span></div>" +
      '<div class="site-summary">' +
      '<span class="site-sum"><b>' + esc(sites.length) + "</b>곳 중 <b>" + esc(online) + "</b>곳 정상</span>" +
      '<span class="site-sum">평균 응답 <b>' + esc(avg) + "ms</b></span>" +
      '<span class="site-sum">구글 검색 등록 <b>' + esc(scOk) + "/" + esc(sites.length) + "</b></span>" +
      '<span class="site-sum">GA4 연결 <b>' + esc(gaOk) + "/" + esc(sites.length) + "</b></span>" +
      '<span class="site-sum">애드센스 등록 <b>' + esc(adsOk) + "/" + esc(sites.length) + "</b></span>" +
      '<span class="site-sum">접속 상태 · 최신 콘텐츠 · GitHub 배포 · 구글 검색·방문·애드센스</span>' +
      "</div>" +
      '<div class="site-grid">';

    html += sites.map(function (site) {
      var ok = site.status === 200;
      var gh = site.github || {};
      var content = site.content || {};
      var contentHtml;
      if (content.url) {
        contentHtml = '<a href="' + esc(content.url) + '" target="_blank" rel="noopener">' + esc(content.title) + "</a>";
      } else {
        contentHtml = esc(content.title);
      }
      return '<div class="site">' +
        '<div class="site-top">' +
        '<span class="site-icon" aria-hidden="true">' + esc(site.icon || "🌐") + "</span>" +
        '<div class="site-id"><strong>' + esc(site.name) + "</strong>" +
        '<a class="site-host" href="' + esc(site.url) + '" target="_blank" rel="noopener">' + esc(site.host) + " ↗</a></div>" +
        badge(site.status + " · " + site.ms + "ms", ok ? "green" : "red") +
        "</div>" +
        siteRow(content.label || "최신 콘텐츠", contentHtml +
          '<span class="site-meta">' + esc(content.meta || "") + "</span>") +
        sitePerf(site) +
        '<div class="site-row"><span class="site-label">GitHub</span><span class="site-value">' +
        '<span class="site-push">최근 푸시 ' + esc(gh.push || "-") + "</span>" +
        '<span class="site-meta">' + esc(gh.commit || "") + "</span>" +
        (gh.ci ? '<span class="site-ci">' + badge(gh.ci + (gh.ciAt ? " · " + gh.ciAt : ""), gh.ciTone || "slate", true) + "</span>" : "") +
        "</span></div>" +
        '<div class="site-foot"><span>' + esc(site.platform || "") + " · " + esc(site.repo) + "</span>" +
        '<a href="' + esc(site.repoUrl) + '" target="_blank" rel="noopener">커밋 보기 →</a></div>' +
        "</div>";
    }).join("");

    html += "</div>";
    if (websites.note) { html += '<p class="card-note">' + esc(websites.note) + "</p>"; }
    html += "</article>";
    return html;
  }

  /* -------------------------------------------------------------- 어린이집 */
  function renderDaycare(daycare) {
    var host = byId("body-daycare");
    var centers = daycare.centers || [];
    var account = daycare.account || {};
    var summary = daycare.summary || {};
    var roomCount = centers.filter(function (c) {
      return c.zero && c.zero.enrolled < c.zero.capacity;
    }).length;

    var html = "";

    html += '<div class="account-banner">' +
      '<span class="ab-icon" aria-hidden="true">📝</span>' +
      '<div class="ab-body"><strong>입소대기 신청 전 준비가 필요합니다</strong>' +
      "<p>" + esc(account.message || "") + "</p></div>" +
      '<div class="account-figures">' +
      "<div><b>" + num(account.registeredChildren) + "</b><span>등록 아동</span></div>" +
      "<div><b>" + num(account.applications) + "</b><span>대기 신청</span></div>" +
      "</div></div>";

    html += '<div class="stat-grid">' +
      '<div class="stat"><div class="stat-label">추적 중</div><div class="stat-value">' + num(centers.length) + "<small>곳</small></div>" +
      '<div class="stat-hint">명일로 ' + num(summary.myeongil) + " · 진황도로 " + num(summary.jinhwang) + "</div></div>" +
      '<div class="stat"><div class="stat-label">대기 합계</div><div class="stat-value">' + num(summary.waitingTotal) + "<small>명</small></div>" +
      '<div class="stat-hint">전체 연령 합산 · ' + esc(daycare.comparedTo) + " 대비</div></div>" +
      '<div class="stat"><div class="stat-label">마지막 점검</div><div class="stat-value" style="font-size:1.1rem">' + esc(daycare.checkedAt) + "</div>" +
      '<div class="stat-hint">' + esc(daycare.comparedTo) + " 대비 변동</div></div>" +
      '<div class="stat"><div class="stat-label">0세반 여유</div><div class="stat-value">' + num(roomCount) + "<small>곳</small></div>" +
      '<div class="stat-hint">정원 > 현원인 곳</div></div>' +
      "</div>";

    html += '<div class="card">' +
      '<div class="controls">' +
      '<div class="search-box"><input id="dc-search" type="search" placeholder="어린이집 이름·주소 검색" autocomplete="off" aria-label="어린이집 검색"></div>' +
      '<div class="chips" id="dc-road" role="group" aria-label="지역 필터">' +
      '<button class="chip" type="button" data-road="all" aria-pressed="true">전체</button>' +
      '<button class="chip" type="button" data-road="명일로" aria-pressed="false">명일로</button>' +
      '<button class="chip" type="button" data-road="진황도로" aria-pressed="false">진황도로</button>' +
      "</div>" +
      '<div class="select-wrap"><select id="dc-sort" aria-label="정렬 기준">' +
      SORTS.map(function (sort) { return '<option value="' + sort.id + '">' + esc(sort.label) + "</option>"; }).join("") +
      "</select></div>" +
      "</div>" +
      '<div class="card-head" style="margin:14px 0 8px"><h3 class="card-title">대기 현황</h3>' +
      '<span class="card-sub" id="dc-count"></span></div>' +
      '<div class="dc-table" id="dc-table" role="table" aria-label="어린이집 대기 현황"></div>' +
      '<div class="result-line" style="margin-top:10px"><span>0세반·정원·현원은 기존 공시 기준, 대기 인원은 전체 연령 합산입니다.</span>' +
      "<span>전일 대비: ▲ 증가 · ▼ 감소</span></div>" +
      (daycare.note ? '<p class="card-note">' + esc(daycare.note) + "</p>" : "") +
      (summary.note ? '<p class="card-sub" style="margin-top:8px">' + esc(summary.note) + "</p>" : "") +
      "</div>";

    host.innerHTML = html;

    var search = byId("dc-search");
    var sortSelect = byId("dc-sort");
    var roadGroup = byId("dc-road");
    if (search) {
      search.value = state.query;
      search.addEventListener("input", function () {
        state.query = search.value;
        paintDaycareRows();
      });
    }
    if (sortSelect) {
      sortSelect.value = state.sort;
      sortSelect.addEventListener("change", function () {
        state.sort = sortSelect.value;
        paintDaycareRows();
      });
    }
    if (roadGroup) {
      roadGroup.addEventListener("click", function (event) {
        var chip = event.target.closest ? event.target.closest("[data-road]") : null;
        if (!chip) { return; }
        state.road = chip.getAttribute("data-road");
        var chips = roadGroup.querySelectorAll("[data-road]");
        for (var i = 0; i < chips.length; i += 1) {
          chips[i].setAttribute("aria-pressed", String(chips[i].getAttribute("data-road") === state.road));
        }
        paintDaycareRows();
      });
    }
    paintDaycareRows();
  }

  function sortCenters(list, sortId) {
    var arr = list.slice();
    arr.sort(function (a, b) {
      if (sortId === "waiting-desc") { return b.total.waiting - a.total.waiting; }
      if (sortId === "capacity-desc") { return b.total.capacity - a.total.capacity; }
      if (sortId === "walk-asc") {
        if (a.walkMin == null && b.walkMin == null) { return a.total.waiting - b.total.waiting; }
        if (a.walkMin == null) { return 1; }
        if (b.walkMin == null) { return -1; }
        return a.walkMin - b.walkMin;
      }
      if (sortId === "name") { return a.name.localeCompare(b.name, "ko"); }
      return a.total.waiting - b.total.waiting;
    });
    return arr;
  }

  function paintDaycareRows() {
    if (!DATA || !DATA.daycare) { return; }
    var table = byId("dc-table");
    var countLine = byId("dc-count");
    if (!table) { return; }
    var query = state.query.trim().toLowerCase();
    var centers = (DATA.daycare.centers || []).filter(function (center) {
      if (state.road !== "all" && center.road !== state.road) { return false; }
      if (!query) { return true; }
      var haystack = [center.name, center.address, center.type, center.road].join(" ").toLowerCase();
      return haystack.indexOf(query) >= 0;
    });
    centers = sortCenters(centers, state.sort);

    var head = '<div class="dc-row dc-head" role="row">' +
      "<span>어린이집</span><span>구분</span><span>0세반</span><span>정원/현원</span><span>대기</span><span>전일</span><span>신학기</span>" +
      "</div>";

    var rows = centers.map(function (center) {
      var chg = changeText(center.total.change);
      var zeroHtml;
      if (center.zero) {
        var room = center.zero.enrolled < center.zero.capacity ? center.zero.capacity - center.zero.enrolled : 0;
        zeroHtml = '<div class="cell dc-num' + (room > 0 ? " room" : "") + '" data-label="0세반" title="' +
          (center.zero.classes ? center.zero.classes + "개 반" : "반 정보 없음") + '">' +
          num(center.zero.capacity) + " <small>/ " + num(center.zero.enrolled) + "</small>" +
          (room > 0 ? ' <small class="room-tag">여유 ' + room + "</small>" : "") +
          "</div>";
      } else {
        zeroHtml = '<div class="cell dc-num" data-label="0세반"><small>미공시</small></div>';
      }
      return '<div class="dc-row" role="row">' +
        '<div class="dc-name"><strong>' + esc(center.name) + "</strong><span>" + esc(center.type) + " · " +
        esc(center.address) + (center.walkLabel ? " · " + esc(center.walkLabel) : "") + "</span></div>" +
        '<div class="cell dc-type" data-label="구분">' + esc(center.type) + "</div>" +
        zeroHtml +
        '<div class="cell dc-num" data-label="정원/현원">' + num(center.total.capacity) + " <small>/ " + num(center.total.enrolled) + "</small></div>" +
        '<div class="cell dc-wait' + (center.total.waiting >= 100 ? " hot" : "") + '" data-label="대기">' + num(center.total.waiting) + "</div>" +
        '<div class="cell dc-change ' + chg.cls + '" data-label="전일">' + chg.text + "</div>" +
        '<div class="cell dc-num" data-label="신학기">' + num(center.total.newSemester) + "</div>" +
        "</div>";
    }).join("");

    table.innerHTML = head + (rows || '<div class="dc-empty">조건에 맞는 어린이집이 없습니다.</div>');

    if (countLine) {
      var sortLabel = "";
      SORTS.forEach(function (sort) { if (sort.id === state.sort) { sortLabel = sort.label; } });
      countLine.textContent = (DATA.daycare.centers || []).length + "곳 중 " + centers.length + "곳 표시 · " + sortLabel;
    }
  }

  /* ---------------------------------------------------------------- 네이버 */
  function renderNaver(naver) {
    var host = byId("body-naver");
    var points = naver.points || {};
    var earned = points.lastEarned || {};
    var html = "";

    html += '<div class="grid-2">' +
      '<div class="balance-card">' +
      '<span class="balance-label">네이버페이 포인트 잔액</span>' +
      '<span class="balance-value">' + num(points.balance) + "<small>원</small></span>" +
      '<span class="balance-sub">최근 적립 +' + num(earned.amount) + "원 · " + esc(earned.label) + " · " + esc(earned.date) + "</span>" +
      "</div>" +
      '<div class="card">' +
      '<div class="card-head"><h3 class="card-title">점검 상태</h3>' +
      badge(naver.blocked ? "조회 차단" : (naver.pendingConfirmations > 0 ? "확인 필요" : "이상 없음"),
        naver.blocked ? "amber" : (naver.pendingConfirmations > 0 ? "amber" : "green")) + "</div>" +
      '<dl class="kv-list">' +
      '<div class="kv"><dt>구매확정 대기</dt><dd><b>' + num(naver.pendingConfirmations) + "건</b>" +
      (naver.blocked ? ' <span class="muted">(마지막 확인 기준)</span>' : "") + "</dd></div>" +
      '<div class="kv"><dt>마지막 점검</dt><dd>' + esc(naver.lastChecked) + "</dd></div>" +
      '<div class="kv"><dt>다음 점검</dt><dd>' + esc(naver.nextCheck) + "</dd></div>" +
      (naver.account && naver.account.id ? '<div class="kv"><dt>계정</dt><dd>' + esc(naver.account.id) + "</dd></div>" : "") +
      "</dl>" +
      (points.note ? '<p class="card-note">' + esc(points.note) + "</p>" : "") +
      "</div></div>";

    if (naver.blocked) {
      html += '<div class="block-note">' +
        '<strong>⛔ ' + esc(naver.blocked.since) + "부터 조회 차단 · " + num(naver.blocked.days) + "일째</strong>" +
        "<p>" + esc(naver.blocked.message) + "</p></div>";
    }

    html += '<div class="card">' +
      '<div class="card-head"><h3 class="card-title">✍️ 작성 가능한 리뷰</h3>' +
      '<span class="card-sub">' + ((naver.reviews || []).length ? (naver.reviews || []).length + "건 대기" : "없음") + "</span></div>";

    if ((naver.reviews || []).length) {
      html += (naver.reviews || []).map(function (review) {
        return '<div class="review-card" style="margin-bottom:10px">' +
          '<div class="review-top"><span class="review-title">' + esc(review.product) + " · " + num(review.count) + "건</span>" +
          badge(dday(review.deadline) + " (기한 " + review.deadline + ")", ddayTone(review.deadline)) + "</div>" +
          '<div class="review-meta">예상 적립 <b>' + num(review.expectedPoints) + "원</b> · " + esc(review.reason) + "</div>" +
          '<div class="review-waiting">' + esc(review.awaiting) + "</div>" +
          "</div>";
      }).join("");
    } else {
      html += '<p class="card-sub">작성 가능한 리뷰가 없습니다.</p>';
    }

    html += '<p class="card-note">' + esc(naver.note || "") + "</p></div>";

    html += '<div class="card">' +
      '<div class="card-head"><h3 class="card-title">최근 적립·구매확정 기록</h3></div>' +
      '<div class="timeline">' + (naver.history || []).map(function (item) {
        return '<div class="tl-item">' +
          '<span class="tl-date">' + esc(item.date) + "</span>" +
          '<span class="tl-body"><b>' + esc(item.label) + "</b>" +
          (item.points != null ? ' <span class="tl-points">+' + num(item.points) + "원</span>" : "") +
          "<span>" + esc(item.detail) + "</span></span></div>";
      }).join("") + "</div></div>";

    host.innerHTML = html;
  }

  /* ------------------------------------------------------------ 브리핑·건강 */
  function renderHealth(health) {
    var host = byId("body-health");
    var weather = health.weather || {};
    var dust = weather.dust || {};
    var course = health.course || {};
    var indoor = health.indoor || {};
    var wrist = health.wrist || {};
    var html = "";

    html += '<div class="weather-hero">' +
      '<div class="weather-top">' +
      '<span class="weather-temp">' + esc(weather.low) + " <small>/</small> " + esc(weather.high) + "</span>" +
      '<span class="dust-badge">미세먼지 ' + esc(dust.level) + "</span>" +
      '<span class="weather-place">' + esc(weather.place) + " · " + esc(health.dateLabel) + "</span>" +
      "</div>" +
      '<div class="stat-grid">' +
      '<div class="stat"><div class="stat-label">체감</div><div class="stat-value">' + esc(weather.apparent) + "</div><div class=\"stat-hint\">" + esc(weather.summary) + "</div></div>" +
      '<div class="stat"><div class="stat-label">강수 확률</div><div class="stat-value">' + esc(weather.precip) + "</div><div class=\"stat-hint\">일출 " + esc(weather.sunrise) + " · 일몰 " + esc(weather.sunset) + "</div></div>" +
      '<div class="stat"><div class="stat-label">PM10 / PM2.5</div><div class="stat-value">' + num(dust.pm10) + " / " + num(dust.pm25) + "</div><div class=\"stat-hint\">" + esc(dust.measuredAt) + " · ㎍/㎥</div></div>" +
      "</div>" +
      '<p class="advice">' + esc(weather.advice) + "</p>" +
      '<p class="card-sub">' + esc(dust.outlook) + "</p>" +
      "</div>";

    html += '<div class="grid-2">';

    html += '<div class="card">' +
      '<div class="card-head"><h3 class="card-title">🚶 오늘의 8,000보 코스</h3>' + badge(course.badge || "추천", "cyan") + "</div>" +
      '<h4 class="latest-title">' + esc(course.name) + "</h4>" +
      '<p class="card-sub" style="margin-bottom:10px">' + esc(course.subtitle) + "</p>" +
      '<div class="steps-meter"><div class="meter"><span></span></div>' +
      '<div class="review-meta">목표 <b>' + num(course.steps) + "보</b> · " + esc(course.distance) + "</div></div>" +
      '<dl class="kv-list" style="margin-top:12px">' +
      '<div class="kv"><dt>개방</dt><dd>' + esc(course.open) + "</dd></div>" +
      '<div class="kv"><dt>이동</dt><dd>' + esc(course.access) + "</dd></div>" +
      "</dl>" +
      '<div class="course-list" style="margin-top:10px">' + (course.highlights || []).map(function (item) {
        return '<span class="highlight-tag">· ' + esc(item) + "</span>";
      }).join(" ") + "</div>" +
      (course.mapUrl ? '<p style="margin-top:12px"><a class="highlight-tag" href="' + esc(course.mapUrl) + '" target="_blank" rel="noopener">🗺️ 코스 안내 보기</a></p>' : "") +
      "</div>";

    html += '<div class="card">' +
      '<div class="card-head"><h3 class="card-title">🏬 실내 대안</h3>' + badge(indoor.badge || "실내 대안", "amber") + "</div>" +
      '<h4 class="latest-title">' + esc(indoor.name) + "</h4>" +
      '<dl class="kv-list" style="margin-top:10px">' +
      '<div class="kv"><dt>운영 시간</dt><dd><b>' + esc(indoor.hours) + "</b></dd></div>" +
      '<div class="kv"><dt>이동</dt><dd>' + esc(indoor.access) + "</dd></div>" +
      "</dl>" +
      '<p class="card-note">' + esc(indoor.reason) + "</p>" +
      (indoor.advice ? '<p class="card-sub" style="margin-top:10px">' + esc(indoor.advice) + "</p>" : "") +
      "</div>";

    html += "</div>";

    html += '<div class="card">' +
      '<div class="card-head"><h3 class="card-title">🏃 손목닥터9988</h3>' + badge("매일 " + (wrist.time || "22:30"), "violet", true) + "</div>" +
      '<div class="stat-grid">' +
      '<div class="stat"><div class="stat-label">목표</div><div class="stat-value">' + num(wrist.targetSteps) + "<small>보</small></div><div class=\"stat-hint\">하루 8,000보</div></div>" +
      '<div class="stat"><div class="stat-label">보상</div><div class="stat-value">' + num(wrist.reward) + "<small>p</small></div><div class=\"stat-hint\">" + esc(wrist.expiry) + "</div></div>" +
      '<div class="stat"><div class="stat-label">알림</div><div class="stat-value" style="font-size:1.1rem">' + esc(wrist.time) + "</div><div class=\"stat-hint\">매일 밤 정기 알림</div></div>" +
      "</div>" +
      '<p class="card-note">' + esc(wrist.note) + "</p></div>";

    if (health.note) {
      html += '<p class="card-sub" style="padding:0 4px">' + esc(health.note) + "</p>";
    }

    host.innerHTML = html;
  }

  /* --------------------------------------------------------- 할 일·스케줄 */
  function renderTasks(tasks, schedule) {
    var host = byId("body-tasks");
    var html = "";

    html += '<div class="task-grid">' + (tasks || []).map(function (task) {
      var dueBadge = task.due ? badge(dday(task.due), ddayTone(task.due)) : "";
      return '<button class="task" type="button" data-goto="' + esc(task.tab || "all") + '">' +
        '<span class="task-top"><span class="task-title">' + esc(task.title) + "</span>" +
        badge(task.status, task.tone || "slate") + "</span>" +
        '<span class="task-detail">' + esc(task.detail) + "</span>" +
        '<span class="task-foot">' + (task.due ? "<span>기한 " + esc(task.due) + "</span>" + dueBadge : "<span>기한 없음</span>") +
        '<span class="go">해당 탭 보기 →</span></span>' +
        "</button>";
    }).join("") + "</div>";

    html += '<div class="card">' +
      '<div class="card-head"><h3 class="card-title">📌 매일 정기 스케줄</h3>' +
      '<span class="card-sub">' + esc(schedule.date) + " 기준</span></div>" +
      '<div class="schedule-list">' + (schedule.items || []).map(function (item) {
        return '<div class="sched ' + esc(item.today) + '">' +
          '<span class="sched-time">' + esc(item.time) + "</span>" +
          '<span class="sched-body"><strong>' + esc(item.title) + "</strong><span>" + esc(item.detail) + "</span></span>" +
          '<span class="sched-meta">' + badge(item.todayLabel, item.tone || (item.today === "done" ? "green" : "cyan")) +
          "<small>최근 실행 " + esc(item.lastRun) + "</small></span>" +
          "</div>";
      }).join("") + "</div>" +
      '<p class="card-note">시각은 등록된 정기 액션 기준입니다. 실행은 시스템이 몇 분 늦게 시작할 수 있습니다.</p>' +
      "</div>";

    host.innerHTML = html;

    host.addEventListener("click", function (event) {
      var btn = event.target.closest ? event.target.closest("[data-goto]") : null;
      if (btn) { setTab(btn.getAttribute("data-goto"), true); }
    });
  }

  /* ------------------------------------------------------------- 바로가기 */
  function renderLinks(links) {
    var host = byId("link-grid");
    if (!host) { return; }
    host.innerHTML = (links || []).map(function (link) {
      return '<a class="link-chip" href="' + esc(link.url) + '" target="_blank" rel="noopener">' +
        '<span class="link-icon" aria-hidden="true">' + esc(link.icon) + "</span>" +
        '<span class="link-text"><b>' + esc(link.label) + "</b><span>" + esc(link.sub) + "</span></span></a>";
    }).join("");
  }

  function renderFooter(footer, meta) {
    var note = byId("footer-note");
    var source = byId("footer-source");
    if (note && footer.note) { note.textContent = footer.note; }
    if (source) {
      var next = (footer.nextUpdates || []).map(function (item) {
        return "<span><b>" + esc(item.time) + "</b> " + esc(item.label) + "</span>";
      }).join("");
      source.innerHTML = '<span class="footer-scroll">다음 업데이트: ' + next + "</span>" +
        (meta.sourceNote ? "<span>기준: " + esc(meta.sourceNote) + "</span>" : "") +
        "<span>최종 갱신: " + esc(meta.updatedAt || "") + "</span>";
    }
  }

  /* ----------------------------------------------------------------- 초기화 */
  function init() {
    applyTheme(readSavedTheme());
    bindThemeToggle();
    buildTabs();

    var hash = "";
    try { hash = String(window.location.hash || "").replace("#", ""); } catch (err) { hash = ""; }
    setTab(hash || "all", false);

    loadData()
      .then(function (data) {
        if (!data || !data.meta) { throw new Error("데이터 형식이 올바르지 않습니다."); }
        DATA = data;
        render(data);
      })
      .catch(function () {
        var error = byId("load-error");
        if (error) { error.hidden = false; }
      });
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }

  window.DashboardApp = {
    setTab: setTab,
    getData: function () { return DATA; }
  };
})();
