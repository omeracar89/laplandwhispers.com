// GET /api/live – tells the front page whether the house camera is on air and whether YouTube
// lets it play on this site. The check runs here, so a visitor's browser does not contact YouTube
// before they start the live view.
import { liveState } from '../_live.js';

export async function onRequestGet(context) {
  return new Response(JSON.stringify(await liveState(context)), {
    headers: { 'Content-Type': 'application/json; charset=utf-8', 'Cache-Control': 'public, max-age=60' },
  });
}
