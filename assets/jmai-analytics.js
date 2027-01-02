(function (w) {
  "use strict";
  const API = "https://pcuofvwabfjoumjahgsh.supabase.co/rest/v1/";
  const KEY = "sb_publishable_MoVlOTrEIZqqbHlmg_L5KA_Q3fm8YaV";
  const SESSION_IDLE_MS = 30 * 60 * 1000;
  function store(key, value) {
    try {
      if (value === undefined) return w.sessionStorage.getItem(key);
      w.sessionStorage.setItem(key, value);
    } catch (_) {}
    return null;
  }
  function hostOf(url) {
    try { return new URL(url).hostname.toLowerCase(); } catch (_) { return ""; }
  }
  function tag(value) {
    // Campaign identifiers must never contain answers or free text.
    return /^[a-z0-9_-]{1,80}$/i.test(value || "") ? value : null;
  }
  function aiSource(value) {
    switch (String(value || "").toLowerCase().trim()) {
      case "chatgpt.com": return "chatgpt";
      case "perplexity.ai": return "perplexity";
      case "copilot.microsoft.com": return "copilot";
      case "gemini.google.com": return "gemini";
      default: return null;
    }
  }
  function sourceTag(value) {
    return aiSource(value) || tag(value);
  }
  function normalizeSource(raw, referrer) {
    const value = String(raw || "").toLowerCase().trim();
    const host = hostOf(referrer);
    if (["facebook", "fb"].includes(value) || /(^|\.)facebook\.com$/.test(host)) return "facebook";
    if (value === "zhihu" || /(^|\.)zhihu\.com$/.test(host)) return "zhihu";
    if (value === "weibo" || /(^|\.)weibo\.com$/.test(host) || host === "weibo.cn") return "weibo";
    if (["x", "twitter"].includes(value) || /(^|\.)(x|twitter)\.com$/.test(host) || host === "t.co") return "x";
    if (value === "threads" || /(^|\.)threads\.(net|com)$/.test(host)) return "threads";
    if (["wechat_official", "mp"].includes(value) || host === "mp.weixin.qq.com") return "wechat_official";
    if (["wechat", "weixin", "wechat_group"].includes(value) || /(^|\.)weixin\.qq\.com$/.test(host)) return "wechat";
    if (["friend", "buddy", "challenge", "challenge_done", "return"].includes(value)) return "friend_referral";
    if (aiSource(value) || (!value && aiSource(host))) return "ai_assistant";
    if (value) return tag(value) || "external_campaign";
    if (!host) return "direct";
    if (host === w.location.hostname.toLowerCase()) return "internal";
    if (/(google|bing|yahoo|baidu)\./.test(host)) return "organic_search";
    return "external_referral";
  }
  function uuid() {
    if (w.crypto && w.crypto.randomUUID) return w.crypto.randomUUID();
    return "xxxxxxxx-xxxx-4xxx-yxxx-xxxxxxxxxxxx".replace(/[xy]/g, function (c) {
      const r = Math.floor(Math.random() * 16);
      return (c === "x" ? r : (r & 3) | 8).toString(16);
    });
  }
  function create(options) {
    const scope = options.scope || options.table;
    const params = new URLSearchParams(w.location.search);
    const referrer = w.document.referrer || "";
    // Use one anonymous session/attribution across main-site and second-opinion pages.
    // This permits aggregate funnel analysis without collecting identity or medical data.
    // V3 keys deliberately start a fresh baseline; historical scoped sessions are unchanged.
    const sidKey = options.sessionKey || "jmai_sid_global_v3";
    const activityKey = "jmai_activity_global_v3";
    const attributionKey = "jmai_attr_global_v3";
    if (params.get("jmai_qa") === "1") store("jmai_qa_v1", "1");
    if (params.get("jmai_qa") === "0") store("jmai_qa_v1", "0");
    const hostname = w.location.hostname.toLowerCase();
    const isTest = params.get("jmai_qa") === "1" || store("jmai_qa_v1") === "1";
    const isPreview = !["japanmedai.com", "www.japanmedai.com"].includes(hostname);
    const isAutomated = !!w.navigator.webdriver || /bot|crawler|spider|headless/i.test(w.navigator.userAgent || "");
    const excluded = isTest || isPreview || isAutomated;
    let sessionId = store(sidKey);
    let lastActivity = Number(store(activityKey)) || 0;
    let attribution = null;
    try { attribution = JSON.parse(store(attributionKey) || "null"); } catch (_) {}
    const sent = new Set();
    function newAttribution() {
      return {
        source: normalizeSource(params.get("utm_source"), referrer),
        utm_source: sourceTag(params.get("utm_source")),
        utm_medium: tag(params.get("utm_medium")),
        utm_campaign: tag(params.get("utm_campaign")),
        utm_content: tag(params.get("utm_content")),
        referrer_host: hostOf(referrer)
      };
    }
    function ensureSession() {
      const now = Date.now();
      if (!sessionId || (lastActivity && now - lastActivity > SESSION_IDLE_MS)) {
        sessionId = uuid();
        attribution = newAttribution();
        sent.clear();
        store(sidKey, sessionId);
      }
      if (!attribution) attribution = newAttribution();
      lastActivity = now;
      store(activityKey, String(now));
      store(attributionKey, JSON.stringify(attribution));
    }
    ensureSession();
    function track(eventName, data) {
      if (excluded) return Promise.resolve({ skipped: true, reason: "test_preview_or_automation" });
      ensureSession();
      const details = {
        page_version: options.pageVersion || "legacy",
        locale: w.document.documentElement.lang || "unknown",
        is_test: false,
        utm_content: tag(attribution.utm_content),
        referrer_host: attribution.referrer_host || null
      };
      // Never send type, answers, medical summaries or contact fields.
      ["kind", "invite_kind", "funnel_step", "cta_id", "cta_position"].forEach(function (key) {
        if (data && tag(data[key])) details[key] = data[key];
      });
      // Fixed-schema QA feedback metadata only; never accept free text or clinical data.
      if (eventName === "qa_feedback" && data && /^s-\d{3}$/.test(data.qid || "") && ["concepts","quality","indications","safety","evidence"].includes(data.theme) && typeof data.helpful === "boolean") {
        details.qid = data.qid;
        details.theme = data.theme;
        details.helpful = data.helpful;
      }
      // WeChat source code from #62 (video/post code such as G6A, or "官网" when none).
      if (data && (/^[A-Z0-9_-]{1,24}$/.test(data.source_code || "") || data.source_code === "官网")) details.source_code = data.source_code;
      if (data && typeof data.code_from_url === "boolean") details.code_from_url = data.code_from_url;
      ["day_index", "days"].forEach(function (key) {
        if (data && Number.isInteger(data[key]) && data[key] >= 0 && data[key] <= 7) details[key] = data[key];
      });
      return w.fetch(API + options.table, {
        method: "POST", keepalive: true,
        headers: { apikey: KEY, "Content-Type": "application/json", Prefer: "return=minimal" },
        body: JSON.stringify({
          session_id: sessionId, event_name: eventName, source: attribution.source,
          utm_source: tag(attribution.utm_source), utm_medium: tag(attribution.utm_medium),
          utm_campaign: tag(attribution.utm_campaign), page_path: w.location.pathname,
          referrer: attribution.referrer_host ? "https://" + attribution.referrer_host : null,
          event_data: details
        })
      }).then(function (response) { return { ok: response.ok, status: response.status }; })
        .catch(function () { return { ok: false, reason: "network" }; });
    }
    function trackOnce(eventName, data, onceKey) {
      ensureSession();
      const dedupeKey = onceKey || eventName;
      if (sent.has(dedupeKey)) return Promise.resolve({ skipped: true, reason: "already_sent" });
      sent.add(dedupeKey);
      return track(eventName, data).then(function (result) {
        if (result && result.ok === false) sent.delete(dedupeKey);
        return result;
      });
    }
    return {
      get sessionId() { return sessionId; }, get source() { return attribution.source; },
      excluded: excluded, track: track, trackOnce: trackOnce
    };
  }
  w.JMAIAnalytics = { create: create };
})(window);

(function () {
  "use strict";

  const LOGO = "/assets/bunto-official-logo.png";
  const WECHAT_ID = "JAPANYAO111";
  const CODE_STORE_KEY = "jmai_content_code_v1";
  const LANG = (document.documentElement.lang || "").toLowerCase();
  const T = LANG.indexOf("en") === 0 ? {
    btn: "Copy WeChat ID ", done: "✓ WeChat ID copied", copied: "WeChat ID copied: ", manual: "Please copy the WeChat ID manually: ",
    withCode: "When adding us, please write this code in the request note: ",
    noCode: "When adding us, please write the code you saw in the video or post (e.g. H07) in the request note; if none, write \"website\".",
    askTitle: "WeChat ID copied. Which video or post did you see? Enter its code (e.g. H07):", ok: "OK", skip: "Skip", site: "website"
  } : LANG.indexOf("zh-hant") === 0 ? {
    btn: "複製微信號 ", done: "✓ 微信號已複製", copied: "微信號已複製：", manual: "請手動複製微信號 ",
    withCode: "添加好友時請備註來源口令：",
    noCode: "添加好友時請在驗證信息裡備註你在影片或貼文中看到的口令（例如 H07）；沒有口令就備註「官網」",
    askTitle: "微信號已複製。你是在哪條影片或貼文看到我們的？請填寫口令（例如 H07）：", ok: "確定", skip: "略過", site: "官網"
  } : {
    btn: "复制微信号 ", done: "✓ 微信号已复制", copied: "微信号已复制：", manual: "请手动复制微信号 ",
    withCode: "添加好友时请备注来源口令：",
    noCode: "添加好友时请在验证信息里备注你在视频或帖子中看到的口令（例如 H07）；没有口令就备注“官网”",
    askTitle: "微信号已复制。你是在哪条视频或帖子看到我们的？请填写口令（例如 H07）：", ok: "确定", skip: "跳过", site: "官网"
  };

  function cleanCode(value) {
    const code = String(value || "").trim().toUpperCase();
    return /^[A-Z0-9_-]{1,24}$/.test(code) ? code : "";
  }

  function getContentCode() {
    const params = new URLSearchParams(location.search);
    const fromUrl = cleanCode(params.get("code") || params.get("src") || params.get("utm_content"));
    if (fromUrl) {
      try { sessionStorage.setItem(CODE_STORE_KEY, fromUrl); } catch (_) {}
      return fromUrl;
    }
    try { return cleanCode(sessionStorage.getItem(CODE_STORE_KEY)); } catch (_) { return ""; }
  }

  function showToast(message) {
    let toast = document.getElementById("jmaiToast");
    if (!toast) {
      toast = document.createElement("div");
      toast.id = "jmaiToast";
      toast.className = "jmaiToast";
      toast.setAttribute("role", "status");
      toast.setAttribute("aria-live", "polite");
      document.body.appendChild(toast);
    }
    toast.textContent = message;
    /* Pages without jmai.css (e.g. weight-v3): minimal inline styling so the toast is visible. */
    const styled = getComputedStyle(toast).position === "fixed";
    if (!styled) {
      toast.style.cssText = "position:fixed;left:50%;bottom:22px;transform:translateX(-50%);z-index:10001;max-width:92vw;padding:13px 17px;border-radius:14px;background:#10233f;color:#fff;font-weight:700;line-height:1.55;box-shadow:0 14px 42px rgba(16,35,63,.24)";
    }
    toast.classList.add("on");
    if (!styled) toast.style.display = "block";
    clearTimeout(showToast.timer);
    showToast.timer = setTimeout(function () {
      toast.classList.remove("on");
      if (!styled) toast.style.display = "none";
    }, 4200);
  }

  function patchBranding() {
    document.querySelectorAll("img.footerLogo").forEach(function (img) {
      img.src = LOGO;
      img.alt = "BUNTO.CO 文腾株式会社";
    });
  }

  function contactAnalytics() {
    try {
      // The pillar guide is an educational page, not the service funnel: keep it in the site table.
      const isSecondOpinion = location.pathname.indexOf("/second-opinion") === 0 && location.pathname !== "/second-opinion/guide/";
      return window.JMAIAnalytics.create({
        table: isSecondOpinion ? "jmai_second_opinion_events" : "jmai_site_events",
        scope: isSecondOpinion ? "second_opinion" : "site"
      });
    } catch (_) {
      return null;
    }
  }

  async function copyWechat(button, inModal) {
    let copied = false;
    try {
      await navigator.clipboard.writeText(WECHAT_ID);
      copied = true;
    } catch (_) {
      const ta = document.createElement("textarea");
      ta.value = WECHAT_ID;
      ta.setAttribute("readonly", "");
      ta.style.position = "fixed";
      ta.style.opacity = "0";
      document.body.appendChild(ta);
      ta.select();
      try { copied = document.execCommand("copy"); } catch (_) {}
      ta.remove();
    }

    if (button && copied) {
      const old = button.textContent;
      button.textContent = T.done;
      setTimeout(function () { button.textContent = old; }, 1800);
    }

    const head = (copied ? T.copied : T.manual) + WECHAT_ID + (LANG.indexOf("en") === 0 ? ". " : "。");
    const urlCode = getContentCode();
    if (inModal) {
      // 2026-12-31 fix: the popup already shows the optional note; never open a second layer over/under it.
      trackWechat(urlCode || "官网", !!urlCode, copied ? "copy_success" : "copy_manual");
      return;
    }
    if (urlCode) {
      showToast(head + T.withCode + urlCode);
      trackWechat(urlCode, true, copied ? "copy_success" : "copy_manual");
      return;
    }
    askForCode(function (entered) {
      showToast(head + T.withCode + (entered || T.site));
      trackWechat(entered || "官网", false, copied ? "copy_success" : "copy_manual");
    });
  }

  /* wechat_click / email_click carry a fixed funnel_step so one click is never counted as several stages:
     popup_open → copy_success | copy_manual (WeChat); popup_open → copy_email | mail_app (email).
     None of these means a friend request was sent or accepted. Change date: 2027-01-02. */
  function trackWechat(code, fromUrl, step) {
    const a = contactAnalytics();
    if (a) a.track("wechat_click", { source_code: code, code_from_url: fromUrl, funnel_step: step });
  }

  /* Non-blocking in-page input (no prompt()/alert()). Finalizes once: on OK/Enter,
     on Skip, after 30 s, or when the page is hidden (visitor switched to WeChat). */
  function askForCode(done) {
    const old = document.getElementById("jmaiCodeAsk");
    if (old) old.remove();
    const box = document.createElement("div");
    box.id = "jmaiCodeAsk";
    box.setAttribute("role", "dialog");
    box.style.cssText = "position:fixed;left:50%;bottom:18px;transform:translateX(-50%);z-index:10004;width:min(92vw,420px);box-sizing:border-box;padding:14px;border-radius:16px;background:#fff;color:#10233f;border:1px solid #d9e7f5;box-shadow:0 14px 42px rgba(16,35,63,.24);font-size:15px;line-height:1.5";
    const label = document.createElement("label");
    label.textContent = T.askTitle;
    label.style.cssText = "display:block;font-weight:700;margin-bottom:8px";
    const input = document.createElement("input");
    input.type = "text"; input.maxLength = 24; input.placeholder = "H07";
    input.setAttribute("autocapitalize", "characters");
    input.style.cssText = "width:100%;box-sizing:border-box;padding:10px 12px;border:1px solid #c7d7ea;border-radius:10px;font-size:16px";
    label.appendChild(input);
    const row = document.createElement("div");
    row.style.cssText = "display:flex;gap:8px;justify-content:flex-end;margin-top:10px";
    const skip = document.createElement("button");
    skip.type = "button"; skip.textContent = T.skip;
    skip.style.cssText = "padding:9px 14px;border-radius:10px;border:1px solid #c7d7ea;background:#fff;color:#395d86;font-weight:700";
    const ok = document.createElement("button");
    ok.type = "button"; ok.textContent = T.ok;
    ok.style.cssText = "padding:9px 16px;border-radius:10px;border:0;background:#155db4;color:#fff;font-weight:700";
    row.appendChild(skip); row.appendChild(ok);
    box.appendChild(label); box.appendChild(row);
    document.body.appendChild(box);

    let finished = false;
    function finish(useInput) {
      if (finished) return;
      finished = true;
      clearTimeout(timer);
      document.removeEventListener("visibilitychange", onHide);
      window.removeEventListener("pagehide", onHide);
      const code = useInput ? cleanCode(input.value) : "";
      if (code) { try { sessionStorage.setItem(CODE_STORE_KEY, code); } catch (_) {} }
      box.remove();
      done(code);
    }
    function onHide(ev) { if (ev.type === "pagehide" || document.visibilityState === "hidden") finish(true); }
    const timer = setTimeout(function () { finish(true); }, 30000);
    ok.addEventListener("click", function () { finish(true); });
    skip.addEventListener("click", function () { finish(false); });
    input.addEventListener("keydown", function (ev) { if (ev.key === "Enter") finish(true); });
    document.addEventListener("visibilitychange", onHide);
    window.addEventListener("pagehide", onHide);
    try { input.focus({ preventScroll: true }); } catch (_) {}
  }

  function patchContacts() {
    /* Defense in depth: CSS hides WhatsApp before render; JS removes it when available. */
    document.querySelectorAll(".contactItem, .contact").forEach(function (item) {
      const title = item.querySelector("h3");
      if (title && title.textContent.trim().toLowerCase() === "whatsapp") item.remove();
    });

    document.querySelectorAll(".contactItem, .contact").forEach(function (item) {
      const title = item.querySelector("h3");
      const name = title ? title.textContent.trim().toLowerCase() : "";
      if (!title || !["微信", "wechat"].includes(name) || item.querySelector(".jmaiWechatCopy")) return;
      const button = document.createElement("button");
      button.type = "button";
      button.className = "btn alt jmaiWechatCopy";
      button.textContent = T.btn + WECHAT_ID;
      button.addEventListener("click", function () { copyWechat(button); });
      item.appendChild(button);
    });
  }

  function bindAttributionEvents() {
    const a = contactAnalytics();
    if (!a) return;

    document.querySelectorAll('a[href^="mailto:"]').forEach(function (link) {
      // Links turned into the email popup are counted there (funnel_step popup_open), not here.
      link.addEventListener("click", function () { if (!link.dataset.kind) a.track("email_click", { funnel_step: "mail_app" }); });
    });

    document.querySelectorAll('a[href="/second-opinion/"],a[href^="/second-opinion/?"],a[href^="/second-opinion/#"]').forEach(function (link) {
      link.addEventListener("click", function () { a.track("second_opinion_click"); });
    });
  }

  function trackPublicArticleView() {
    // Existing RLS permits landing_view. For numbered, already-public educational
    // articles this records a page-view denominator, not a clinical inquiry.
    // Do not track unnumbered service/tools pages, drafts, or patient content.
    // 2026-11-14: also count the 4 pillar guides (zh-CN + zh-Hant), Traditional 100-QA twins and
    // numbered kampo/medicines/guide articles, so the A2 click funnel has a denominator on every page carrying A2.
    var P = location.pathname;
    if (!(/^\/(?:bnct|checkup|ips|kampo|medicines|guide)\/\d{3}\/$/.test(P) ||
          /^\/(?:bnct|second-opinion|kampo|ips)\/guide\/$/.test(P) ||
          /^\/zh-hant\/(?:bnct|second-opinion|kampo|ips)-guide\/$/.test(P) ||
          /^\/zh-hant\/(?:bnct|checkup|ips)-qa\/$/.test(P) ||
          // 2027-01-02: Traditional drug pages, Kampo zh-tw articles, Kampo 148 profiles and the drug/chronic entry pages
          /^\/zh-hant\/guide\/\d{3}\/$/.test(P) || /^\/kampo\/zh-tw\/\d{3}\/$/.test(P) ||
          /^\/kampo\/(?:zh-tw\/)?formulas\/(?:(?:tj|jp)-\d{3}\/)?$/.test(P) ||
          /^\/(?:medicines\/drug-names|zh-hant\/drug-names|chronic|zh-hant\/chronic|medicines)\/$/.test(P))) return;
    const a = contactAnalytics();
    if (a) a.trackOnce("landing_view", {}, "numbered_article_view");
  }


  /* 2026-12-27 Leo：全站微信号、邮箱加粗，点击弹出二维码／邮箱窗口。
     二维码图片放在 /assets/wechat-qr.png；图片不存在时只显示微信号和复制按钮。 */
  const EMAIL = "wenteng33333@gmail.com";
  const QR = "/assets/wechat-qr.png";
  const C = LANG.indexOf("en") === 0 ? {
    wtitle: "Contact us on WeChat", wtip: "Scan the QR code with WeChat (on a phone, long-press it or save it), or search for the WeChat ID below.", wnoqr: "In WeChat, tap Add Contacts and search for this ID.", copyId: "Copy WeChat ID",
    etitle: "Contact us by email", etip: "Briefly describe your country or region and your question. We usually reply within 1–2 working days.", copyMail: "Copy email address", openMail: "Open email app", copiedMail: "✓ Email copied", close: "Close",
    note: "In the friend-request note, you may write: ", optional: " (optional; no medical details needed)", site: "website", subj: "Website inquiry", src: "Where did you hear about us (search / WeChat article / Zhihu / friend / other): ", region: "Country or region: ", ask: "My question: ", seen: "Page I was reading: "
  } : LANG.indexOf("zh-hant") === 0 ? {
    wtitle: "加微信詢問", wtip: "用微信掃描 QR Code（手機上可長按圖片辨識），或搜尋下方微信號加好友。", wnoqr: "打開微信 →「新增朋友」→ 搜尋下方微信號。", copyId: "複製微信號",
    etitle: "寄電子郵件詢問", etip: "請簡單說明所在國家或地區，以及想了解的問題。", copyMail: "複製電子郵件", openMail: "開啟郵件 App", copiedMail: "✓ 已複製", close: "關閉",
    note: "加好友時，驗證訊息可寫：", optional: "（可不填；不需要寫病情）", site: "官網", subj: "官網詢問", src: "從哪裡知道我們（搜尋／公眾號／知乎／朋友介紹／其他）：", region: "所在國家或地區：", ask: "想了解的問題：", seen: "正在看的頁面："
  } : {
    wtitle: "添加微信咨询", wtip: "用微信扫描二维码（手机上可长按图片识别），或搜索下方微信号添加好友。", wnoqr: "打开微信 →“添加朋友” → 搜索下方微信号。", copyId: "复制微信号",
    etitle: "发邮件咨询", etip: "请简单说明所在国家或地区，以及想了解的问题。", copyMail: "复制邮箱", openMail: "打开邮件应用", copiedMail: "✓ 已复制", close: "关闭",
    note: "加好友时，验证消息可写：", optional: "（可不填；不需要写病情）", site: "官网", subj: "官网咨询", src: "从哪里知道我们（搜索／公众号／知乎／朋友介绍／其他）：", region: "所在国家或地区：", ask: "想咨询的问题：", seen: "正在看的页面："
  };

  function contactStyles() {
    if (document.getElementById("jmaiChipCss")) return;
    const s = document.createElement("style");
    s.id = "jmaiChipCss";
    s.textContent = ".jmaiChip{display:inline;font:inherit;font-weight:800;color:#0b5c4a;background:#e9f6f1;border:1px solid #b9e2d3;border-radius:6px;padding:0 6px;margin:0 2px;cursor:pointer;line-height:inherit;word-break:break-all;text-decoration:none}" +
      ".jmaiChip:hover,.jmaiChip:focus{background:#d5efe5;outline:none}" +
      "#jmaiContactModal{position:fixed;inset:0;z-index:10003;background:rgba(16,35,63,.48);display:flex;align-items:center;justify-content:center;padding:16px}" +
      "#jmaiContactModal .box{width:min(92vw,360px);background:#fff;color:#10233f;border-radius:18px;padding:22px 20px 18px;box-shadow:0 18px 48px rgba(16,35,63,.3);text-align:center;font-size:15px;line-height:1.6}" +
      "#jmaiContactModal h3{margin:0 0 6px;font-size:18px}#jmaiContactModal p{margin:0 0 12px;color:#4a5d74;font-size:14px}" +
      "#jmaiContactModal img{width:220px;height:220px;max-width:100%;object-fit:contain;border:1px solid #e3ebf3;border-radius:12px;margin:4px auto 10px;display:block}" +
      "#jmaiContactModal .val{font-size:20px;font-weight:800;letter-spacing:.5px;margin:4px 0 14px;word-break:break-all}" +
      "#jmaiContactModal .note{margin:-6px 0 14px;font-size:14px;color:#10233f;background:#f3f8f6;border-radius:10px;padding:8px 10px}" +
      "#jmaiContactModal .row{display:flex;gap:8px;justify-content:center;flex-wrap:wrap}" +
      "#jmaiContactModal .row a,#jmaiContactModal .row button{flex:1 1 140px;padding:10px 12px;border-radius:10px;border:1px solid #0b5c4a;background:#0b5c4a;color:#fff;font:inherit;font-weight:700;cursor:pointer;text-decoration:none}" +
      "#jmaiContactModal .row .ghost{background:#fff;color:#0b5c4a}#jmaiContactModal .x{margin-top:10px;background:none;border:0;color:#6a7c90;font:inherit;cursor:pointer}";
    document.head.appendChild(s);
  }

  /* 页面编号（用于来源归因，不含药名或病名）：/guide/411/ → G411，/kampo/042/ → K042，/kampo/formulas/tj-001/ → TJ-001 */
  function pageCode() {
    const p = location.pathname.replace(/^\/zh-hant/, "").replace(/^\/kampo\/zh-tw/, "/kampo");
    let m = p.match(/^\/(guide|kampo|medicines|bnct|checkup|ips)\/(\d{3})\/$/);
    if (m) return { guide: "G", kampo: "K", medicines: "M", bnct: "B", checkup: "C", ips: "I" }[m[1]] + m[2];
    m = p.match(/^\/kampo\/formulas\/((?:tj|jp)-\d{3})\/$/);
    return m ? m[1].toUpperCase() : "";
  }

  /* 邮件模板：主题带页面主题，正文请对方填写来源渠道 */
  function mailtoWithSource() {
    const code = pageCode();
    const subject = C.subj + (code ? "｜" + code : "");
    const body = C.seen + (document.title || "") + "\n" + location.origin + location.pathname + "\n\n" +
      C.src + "\n" + C.region + "\n" + C.ask + "\n";
    return "mailto:" + EMAIL + "?subject=" + encodeURIComponent(subject) + "&body=" + encodeURIComponent(body);
  }

  function closeContactModal() { const m = document.getElementById("jmaiContactModal"); if (m) m.remove(); }

  function openContactModal(kind) {
    closeContactModal();
    const m = document.createElement("div");
    m.id = "jmaiContactModal";
    m.setAttribute("role", "dialog"); m.setAttribute("aria-modal", "true");
    const box = document.createElement("div"); box.className = "box";
    const h = document.createElement("h3"); const tip = document.createElement("p");
    const val = document.createElement("div"); val.className = "val";
    const row = document.createElement("div"); row.className = "row";
    if (kind === "wechat") {
      h.textContent = C.wtitle; tip.textContent = C.wtip; val.textContent = "Japanyao111";
      // 2026-12-27 Leo：新客户来源。验证消息自动带上“官网＋当前药名”，加好友时一眼看出从哪一页来
      const nt = document.createElement("p"); nt.className = "note";
      nt.append(document.createTextNode(C.note));
      // 2026-12-31: optional, and only a page code (e.g. G411), never a drug name or diagnosis.
      const nb = document.createElement("b"); nb.textContent = C.site + (pageCode() ? " " + pageCode() : ""); nt.appendChild(nb);
      nt.append(document.createTextNode(C.optional));
      const img = document.createElement("img"); img.alt = "WeChat QR code Japanyao111"; img.src = QR;
      img.onerror = function () { img.remove(); tip.textContent = C.wnoqr; };
      const b = document.createElement("button"); b.type = "button"; b.textContent = C.copyId;
      b.addEventListener("click", function () { copyWechat(b, true); });
      row.appendChild(b);
      box.append(h, tip, img, val, nt, row);
    } else {
      h.textContent = C.etitle; tip.textContent = C.etip; val.textContent = EMAIL;
      const b = document.createElement("button"); b.type = "button"; b.textContent = C.copyMail;
      b.addEventListener("click", async function () {
        let ok = false;
        try { await navigator.clipboard.writeText(EMAIL); ok = true; } catch (_) {}
        if (ok) { const o = b.textContent; b.textContent = C.copiedMail; setTimeout(function () { b.textContent = o; }, 1800); }
        const t = contactAnalytics(); if (t) t.track("email_click", { funnel_step: ok ? "copy_email" : "copy_manual" });
      });
      const a = document.createElement("a"); a.href = mailtoWithSource(); a.className = "ghost"; a.textContent = C.openMail;
      a.addEventListener("click", function () { const t = contactAnalytics(); if (t) t.track("email_click", { funnel_step: "mail_app" }); });
      row.append(b, a);
      box.append(h, tip, val, row);
    }
    const x = document.createElement("button"); x.type = "button"; x.className = "x"; x.textContent = C.close;
    x.addEventListener("click", closeContactModal);
    box.appendChild(x); m.appendChild(box);
    m.addEventListener("click", function (ev) { if (ev.target === m) closeContactModal(); });
    document.addEventListener("keydown", function esc(ev) { if (ev.key === "Escape") { closeContactModal(); document.removeEventListener("keydown", esc); } });
    document.body.appendChild(m);
  }

  function makeChip(kind, text) {
    const b = document.createElement("button");
    b.type = "button"; b.className = "jmaiChip"; b.dataset.kind = kind; b.textContent = text;
    b.setAttribute("aria-haspopup", "dialog");
    return b;
  }

  function patchContactChips() {
    contactStyles();
    const RE = /(Japanyao111|wenteng33333@gmail\.com)/i;
    const SKIP = /^(SCRIPT|STYLE|NOSCRIPT|TEXTAREA|INPUT|BUTTON|SELECT|OPTION|CODE|PRE|TITLE|HEAD)$/;
    const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT, {
      acceptNode: function (n) {
        if (!RE.test(n.nodeValue)) return NodeFilter.FILTER_REJECT;
        for (let el = n.parentElement; el; el = el.parentElement) {
          if (SKIP.test(el.tagName) || el.id === "jmaiContactModal" || el.id === "jmaiToast" || el.id === "jmaiCodeAsk") return NodeFilter.FILTER_REJECT;
        }
        return NodeFilter.FILTER_ACCEPT;
      }
    });
    const nodes = []; while (walker.nextNode()) nodes.push(walker.currentNode);
    nodes.forEach(function (n) {
      const link = n.parentElement.closest("a");
      if (link) { // 文字在链接里：加粗链接本身，点击改为弹窗
        link.classList.add("jmaiChip");
        link.dataset.kind = /@/.test(n.nodeValue.match(RE)[0]) ? "email" : "wechat";
        return;
      }
      const frag = document.createDocumentFragment();
      n.nodeValue.split(RE).forEach(function (part) {
        if (!part) return;
        if (/^japanyao111$/i.test(part)) frag.appendChild(makeChip("wechat", part));
        else if (/^wenteng33333@gmail\.com$/i.test(part)) frag.appendChild(makeChip("email", part));
        else frag.appendChild(document.createTextNode(part));
      });
      n.parentNode.replaceChild(frag, n);
    });
    // 其余 mailto 链接（如“发邮件咨询 →”）也弹出邮箱窗口
    document.querySelectorAll('a[href^="mailto:' + EMAIL + '"]').forEach(function (a) { a.dataset.kind = "email"; });
    // “查看微信咨询方式 →”等微信入口链接也直接弹出二维码窗口
    document.querySelectorAll('a[data-jmai-id$="_wechat"]').forEach(function (a) { a.dataset.kind = "wechat"; });
    document.addEventListener("click", function (ev) {
      const el = ev.target.closest && ev.target.closest('.jmaiChip,a[data-kind]');
      if (!el || el.closest("#jmaiContactModal")) return;
      ev.preventDefault();
      const t = contactAnalytics();
      if (t) t.track(el.dataset.kind === "wechat" ? "wechat_click" : "email_click", { funnel_step: "popup_open" });
      openContactModal(el.dataset.kind === "wechat" ? "wechat" : "email");
    });
  }

  function init() {
    patchBranding();
    patchContacts();
    try { patchContactChips(); } catch (_) { /* never block analytics or other patches */ }
    bindAttributionEvents();
    trackPublicArticleView();
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
  else init();
})();
/* JMAI_INTERNAL_LINK_TRACKING_V2
   Anonymous navigation only. Tracks legacy data-jmai-track links and the
   existing A2 records-checklist CTA without modifying 138 generated pages.
   Does not read form answers, records, names, medical data or free text. */
(function () {
  "use strict";
  document.addEventListener("click", function (event) {
    var link = event.target && event.target.closest ? event.target.closest("a") : null;
    if (!link) return;
    var annotated = link.hasAttribute && link.hasAttribute("data-jmai-track");
    var isInternal = link.origin === window.location.origin;
    // Audit 2026-11-12: some approved article CTAs have no annotation.
    // Only record fixed destination categories; never send link text, query or form input.
    var isServiceCTA = isInternal && link.pathname === "/second-opinion/";
    var isRecordsCTA = isInternal && link.pathname === "/tools/second-opinion-records/";
    var a2Primary = !!(link.closest && link.closest(".a2Module") && isRecordsCTA);
    if (!annotated && !isServiceCTA && !isRecordsCTA) return;
    try {
      var tracker = window.JMAIAnalytics && window.JMAIAnalytics.create({
        table: "jmai_site_events",
        scope: "site",
        pageVersion: "topic-cluster-v2"
      });
      if (!tracker) return;
      tracker.track("internal_link_click", {
        kind: link.getAttribute("data-jmai-track") || (isServiceCTA ? "second_opinion_service" : "second_opinion_records"),
        cta_id: link.getAttribute("data-jmai-id") || (a2Primary ? "a2_records_primary" : isServiceCTA ? "service_link" : "records_link"),
        cta_position: link.getAttribute("data-jmai-position") || (a2Primary ? "article_footer" : "body")
      });
    } catch (_) {}
  }, { passive: true });
})();
