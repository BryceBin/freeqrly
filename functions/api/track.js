/* Privacy-first analytics: receives front-end events and writes them to
   Cloudflare Analytics Engine. Aggregate counts only: no cookies, no user
   IDs, no raw IP storage, never input content. Field map (blobs appended
   after the original three, so old queries keep working):
   blob1 = type (qr type | page path | action name)
   blob2 = format (png|svg) | method (camera|upload)
   blob3 = UI language
   blob4 = referrer class. Traditional search: google|baidu|bing|yandex|
           duckduckgo|sogou|brave. AI assistants: chatgpt|perplexity|claude|
           gemini|copilot|grok|ai-other. Social: twitter|reddit|facebook|
           linkedin|youtube|community. Otherwise direct|other.
   blob5 = per-tab random session id (sessionStorage, discarded on tab close)
   blob6 = device class (mobile|desktop)
   blob7 = browser family (chrome|safari|firefox|edge|other)
   blob8 = country (Cloudflare request.cf.country, e.g. CN; empty if unknown)
   Never throws. */
const ALLOWED = new Set([
  "page_view",        // {type:pathname}
  "type_select",      // {type:qr type}
  "preset_click",     // {type:bf|xmas|none}
  "qr_download",      // {type, format:png|svg}
  "batch_generate",   // {count}
  "batch_zip",        // {count}
  "scan_decode",      // {method:camera|upload}
  "auth_click",       // {type:login|register|oauth_google|oauth_github}
  "code_create",      // {type:qr type}
  "copy_link",        // {what:dynamic_url}
  "dashboard_view",   // {}
  "dashboard_action", // {type:stats_view|code_edit|code_delete|token_create|token_revoke|checkout|cancel|code_download}
]);

const clean = (v, n) => String(v ?? "").slice(0, n);
const oneOf = (v, list, fb) => list.includes(v) ? v : fb;

export async function onRequest(context) {
  if (context.request.method !== "POST") {
    return new Response("method not allowed", { status: 405 });
  }
  // 2026-11-30: drop beacons from Cloudflare's own AI Search crawler.
  // It executes page JS, so every crawled page fired a page_view and
  // inflated the dashboard (~350/day since 2026-11-26). The UA is only
  // visible here at ingest — Analytics Engine never stores it — so the
  // filter has to live in this handler. Reply identically to a recorded
  // event so the crawler sees no difference. Historical crawler beacons
  // already written (2026-11-26~30) cannot be separated out.
  const ua = context.request.headers.get("user-agent") || "";
  if (ua.toLowerCase().includes("cloudflare-ai-search-external")) {
    return new Response("ok", {
      status: 200,
      headers: { "Content-Type": "text/plain" },
    });
  }
  try {
    const body = await context.request.json();
    const event = clean(body.event, 32);
    if (!ALLOWED.has(event)) return new Response("ok", { status: 200 });
    const sid = /^[0-9a-f]{16}$/.test(body.sid || "") ? body.sid : "";
    const cf = context.request.cf || {};
    const dp = {
      indexes: [event],
      blobs: [
        clean(body.type, 64),
        clean(body.format || body.method, 16),
        clean(body.lang, 8),
        // 传统搜索 / AI 助手 / 社交社区，分三类；旧值 "ai" 保留兼容历史数据
        oneOf(body.ref, [
          "direct", "other",
          "google", "baidu", "bing", "yandex", "duckduckgo", "sogou", "brave",
          "chatgpt", "perplexity", "claude", "gemini", "copilot", "grok", "ai", "ai-other",
          "twitter", "reddit", "facebook", "linkedin", "youtube", "community",
        ], "other"),
        sid,
        oneOf(body.device, ["mobile", "desktop"], "other"),
        oneOf(body.browser, ["chrome", "safari", "firefox", "edge", "other"], "other"),
        clean(cf.country, 2),
      ],
      doubles: [Math.min(Math.max(Number(body.count) || 1, 1), 100000)],
    };
    if (context.env.ANALYTICS) {
      context.env.ANALYTICS.writeDataPoint(dp);
    }
    return new Response("ok", {
      status: 200,
      headers: { "Content-Type": "text/plain" },
    });
  } catch (e) {
    return new Response("ok", { status: 200 });
  }
}
