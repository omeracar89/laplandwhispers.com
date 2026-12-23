// GET /api/live – tells the front page whether the house camera is on air and whether YouTube
// lets it play on this site. The check runs here, so a visitor's browser does not contact YouTube
// before they press play. Any doubt is answered with live: false, and the page then only links to the channel.
const CHANNEL = 'UC8UiVWNFruVXiOKIgEzIFSw';
const HEADERS = { 'Accept-Language': 'en', 'Cookie': 'SOCS=CAI', 'User-Agent': 'Mozilla/5.0 (compatible; site status check)' };
const SECONDS = 120;

export async function onRequestGet({ request, waitUntil }) {
  const key = new Request(new URL('/api/live', request.url));
  const cache = caches.default;
  const hit = await cache.match(key);
  if (hit) return hit;

  let state = { live: false };
  try { state = await check(); } catch (e) { console.error('live check failed', String(e)); }
  const res = new Response(JSON.stringify(state), {
    headers: { 'Content-Type': 'application/json; charset=utf-8', 'Cache-Control': `public, max-age=60, s-maxage=${SECONDS}` },
  });
  waitUntil(cache.put(key, res.clone()));
  return res;
}

async function check() {
  const page = await fetch(`https://www.youtube.com/channel/${CHANNEL}/live`, { headers: HEADERS, signal: AbortSignal.timeout(6000) });
  const html = await page.text();
  const id = (html.match(/<link rel="canonical" href="https:\/\/www\.youtube\.com\/watch\?v=([\w-]{11})"/) || [])[1];
  if (!id || !/"isLive(Now)?":true/.test(html)) return { live: false };
  const watch = `https://www.youtube.com/watch?v=${id}`;
  const embed = await fetch(`https://www.youtube.com/oembed?format=json&url=${encodeURIComponent(watch)}`, { headers: HEADERS, signal: AbortSignal.timeout(6000) });
  return { live: true, id, embed: embed.ok };
}
