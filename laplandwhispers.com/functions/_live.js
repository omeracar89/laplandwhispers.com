// Is the house camera on air, and which broadcast is it? Shared by /api/live and /live.
// YouTube often asks our server to "confirm you're not a bot" on the video page, which then says nothing
// about the broadcast. The channel's list of streams still marks the one on air, so that is read first.
export const CHANNEL = 'UC8UiVWNFruVXiOKIgEzIFSw';
const HEADERS = { 'Accept-Language': 'en', 'Cookie': 'SOCS=CAI', 'User-Agent': 'Mozilla/5.0 (compatible; site status check)' };
const SECONDS = 120;
const REMEMBER = 6 * 3600;   // how long the last broadcast is trusted while YouTube gives no readable answer

export async function liveState({ request, waitUntil }) {
  const cache = caches.default;
  const now = new Request(new URL('/_live/now', request.url)), last = new Request(new URL('/_live/last', request.url));
  const hit = await cache.match(now);
  if (hit) return hit.json();

  let state = await check();
  if (state) { if (state.live) waitUntil(cache.put(last, keep(state, REMEMBER))); }
  else {
    const old = await cache.match(last);
    state = old ? await old.json() : { live: false };
  }
  waitUntil(cache.put(now, keep(state, SECONDS)));
  return state;
}

const keep = (state, seconds) => new Response(JSON.stringify(state), { headers: { 'Content-Type': 'application/json', 'Cache-Control': `public, max-age=${seconds}` } });

const get = (url) => fetch(url, { headers: HEADERS, signal: AbortSignal.timeout(6000) });
const text = (url) => get(url).then((r) => (r.ok ? r.text() : '')).catch((e) => { console.error('live check failed', String(e)); return ''; });

// The state, or null when YouTube's answer could not be read.
async function check() {
  const base = `https://www.youtube.com/channel/${CHANNEL}`;
  const [streams, page] = await Promise.all([text(`${base}/streams`), text(`${base}/live`)]);
  const id = onAir(streams, page);
  if (!id) return streams.includes(`rel="canonical" href="${base}"`) ? { live: false } : null;
  const watch = `https://www.youtube.com/watch?v=${id}`;
  const embed = await get(`https://www.youtube.com/oembed?format=json&url=${encodeURIComponent(watch)}`).then((r) => r.ok).catch(() => false);
  return { live: true, id, embed };
}

export function onAir(streams, page) {
  const listed = streams.match(/"THUMBNAIL_OVERLAY_BADGE_STYLE_LIVE","animationActivationTargetId":"([\w-]{11})"/);
  if (listed) return listed[1];
  const canonical = page.match(/<link rel="canonical" href="https:\/\/www\.youtube\.com\/watch\?v=([\w-]{11})"/);
  return canonical && /"isLive(Now)?":true/.test(page) ? canonical[1] : '';
}
