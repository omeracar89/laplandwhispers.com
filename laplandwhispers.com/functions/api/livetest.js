// Temporary: what YouTube answers to our server. Removed before release.
const C='UC8UiVWNFruVXiOKIgEzIFSw';
const UA={bot:'Mozilla/5.0 (compatible; site status check)',web:'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36'};
const U={live:`https://www.youtube.com/channel/${C}/live`,embed:`https://www.youtube.com/embed/live_stream?channel=${C}`,rss:`https://www.youtube.com/feeds/videos.xml?channel_id=${C}`,streams:`https://www.youtube.com/channel/${C}/streams`};
export async function onRequestGet({request}){
 const out={colo:request.cf&&request.cf.colo};
 for(const [k,u] of Object.entries(U)) for(const [n,ua] of Object.entries(UA)){
  try{const r=await fetch(u,{headers:{'Accept-Language':'en',Cookie:'SOCS=CAI','User-Agent':ua}});const h=await r.text();
  out[k+'/'+n]={s:r.status,url:r.url,len:h.length,canon:(h.match(/<link rel="canonical" href="([^"]+)"/)||[])[1],live:(h.match(/"isLive(?:Now|Content)?":\w+/g)||[]).slice(0,4),play:(h.match(/"playabilityStatus":\{"status":"[^"]+"(,"reason":"[^"]+")?/)||[])[0],ids:[...new Set((h.match(/(?:videoId"?[:>]"?|watch\?v=)[\w-]{11}/g)||[]))].slice(0,3),title:(h.match(/<title>([^<]*)/)||[])[1]};}catch(e){out[k+'/'+n]=String(e)}
 }
 return Response.json(out,{headers:{'Cache-Control':'no-store'}});
}
