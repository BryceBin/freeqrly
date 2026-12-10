// GET /q/:code — dynamic QR redirect / hosted page
// URL type → 302 redirect. Other types → hosted page rendering the content.
import { deviceFromUA, osFromUA, scanFingerprint } from '../_lib/dynamic.js';
import { renderHostedPage } from '../_lib/hosted.js';

export async function onRequest(context) {
  const { request, env, params } = context;
  if (!env.DB) return new Response('Dynamic QR not configured yet', { status: 503 });
  const code = (params.code || '').trim();
  if (!code || code.length > 16) {
    return new Response('Not found', { status: 404 });
  }
  let row;
  try {
    row = await env.DB.prepare('SELECT type, payload, destination FROM codes WHERE code = ?').bind(code).first();
  } catch (e) {
    return new Response('Service temporarily unavailable', { status: 503 });
  }
  if (!row) {
    return new Response('Not found', { status: 404 });
  }
  // Fire-and-forget analytics (fail-open, never blocks response)
  try {
    const ua = request.headers.get('User-Agent') || '';
    const isBot = request.cf && request.cf.client_bot;
    if (!isBot && context.waitUntil) {
      const country = (request.cf && request.cf.country) || 'XX';
      const city = (request.cf && request.cf.city) || '';
      const device = deviceFromUA(ua);
      const os = osFromUA(ua);
      const date = new Date().toISOString().slice(0, 10);
      const ip = request.headers.get('CF-Connecting-IP') || '';
      const p = (async () => {
        try {
          await env.DB.prepare(
            `INSERT INTO daily_stats (code, date, country, city, device, os, count) VALUES (?, ?, ?, ?, ?, ?, 1)
             ON CONFLICT(code, date, country, city, device, os) DO UPDATE SET count = count + 1`
          ).bind(code, date, country, city, device, os).run();
          await env.DB.prepare('UPDATE codes SET total_scans = total_scans + 1 WHERE code = ?').bind(code).run();
          // Unique scan: one fingerprint row per (code, date, IP+UA hash)
          const fp = await scanFingerprint(ip, ua, date);
          await env.DB.prepare(
            `INSERT OR IGNORE INTO scan_fingerprints (code, date, fingerprint) VALUES (?, ?, ?)`
          ).bind(code, date, fp).run();
          // AE: code_scan — same bot gate + failure isolation as the D1 writes
          // above. Field map per functions/api/track.js: blob1=type, blob6=device,
          // blob8=country. No code value recorded (per-code counts stay in D1).
          if (env.ANALYTICS) {
            try {
              env.ANALYTICS.writeDataPoint({
                indexes: ["code_scan"],
                blobs: [row.type || "url", "", "", "", "", device, "", country],
                doubles: [1],
              });
            } catch (err) { /* ignore */ }
          }
          // pvuv: code_scan server event. Needs the PVUV_INGEST_TOKEN Pages
          // secret; fail-open when absent (e.g. local dev). Never blocks the
          // redirect; never throws. visitor_id reuses pvuv's own _pv_id cookie
          // when the scanner's browser already has one (same domain).
          if (env.PVUV_INGEST_TOKEN) {
            try {
              const m = (request.headers.get("Cookie") || "").match(/(?:^|;\s*)_pv_id=([^;]+)/);
              let visitorId = "";
              try { visitorId = m ? decodeURIComponent(m[1]) : ""; } catch { visitorId = m ? m[1] : ""; }
              const rid = new Uint8Array(16); crypto.getRandomValues(rid);
              const eid = "cs_" + Array.from(rid, (x) => x.toString(16).padStart(2, "0")).join("");
              const pvBody = { name: "code_scan", props: { type: row.type || "url", country, device }, id: eid };
              if (visitorId) pvBody.visitor_id = visitorId;
              await fetch("https://in.pvuv.ai/v1/sites/ZjFeCENc/events", {
                method: "POST",
                headers: { Authorization: "Bearer " + env.PVUV_INGEST_TOKEN, "Content-Type": "application/json" },
                body: JSON.stringify(pvBody),
              }).catch(() => {});
            } catch (err) { /* ignore */ }
          }
        } catch (err) { /* ignore */ }
      })();
      context.waitUntil(p);
    }
  } catch (err) { /* ignore */ }

  const type = row.type || 'url';
  const payload = row.payload || row.destination || '';
  if (type === 'url' && payload) {
    return Response.redirect(payload, 302);
  }
  // Non-URL types: serve hosted page (pass code so the "Report this code" link can report it)
  return new Response(renderHostedPage(type, payload, code), {
    headers: { 'Content-Type': 'text/html; charset=utf-8', 'Cache-Control': 'no-store', 'X-Robots-Tag': 'noindex, nofollow' },
  });
}
