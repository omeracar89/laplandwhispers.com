// GET /live – opens the broadcast that is on air right now. The site's links point here, so they
// never need changing when a new broadcast starts. Off air it leads to the channel's live page.
import { CHANNEL, liveState } from './_live.js';

export async function onRequestGet(context) {
  const s = await liveState(context);
  const to = s.live ? `https://www.youtube.com/watch?v=${s.id}` : `https://www.youtube.com/channel/${CHANNEL}/live`;
  return new Response(null, { status: 302, headers: { Location: to, 'Cache-Control': 'no-store', 'X-Robots-Tag': 'noindex' } });
}
