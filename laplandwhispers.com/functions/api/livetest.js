// Temporary: what YouTube answers to our server. Removed before release.
const C='UC8UiVWNFruVXiOKIgEzIFSw',ID='QmtaXJiOpKc';
const U={live:`https://www.youtube.com/channel/${C}/live`,streams:`https://www.youtube.com/channel/${C}/streams`,rss:`https://www.youtube.com/feeds/videos.xml?channel_id=${C}`,watch:`https://www.youtube.com/watch?v=${ID}`};
export async function onRequestGet({request}){
 const k=new URL(request.url).searchParams.get('k'); const r=await fetch(U[k]||U.live,{headers:{'Accept-Language':'en',Cookie:'SOCS=CAI','User-Agent':'Mozilla/5.0 (compatible; site status check)'}});const h=await r.text();
 const at=(re,b,a,n)=>[...h.matchAll(re)].slice(0,n).map(m=>h.slice(Math.max(0,m.index-b),m.index+a));
 return Response.json({colo:request.cf&&request.cf.colo,s:r.status,n:h.split(ID).length-1,id:at(new RegExp(ID,'g'),70,30,6),live:at(/isLive|LIVE_NOW|BADGE_STYLE_LIVE|_LIVE"|watching/g,60,60,8),canon:at(/rel="canonical"/g,0,110,1),cur:at(/"currentVideoEndpoint"/g,0,260,1),play:at(/"playabilityStatus"/g,0,90,1)},{headers:{'Cache-Control':'no-store'}});
}
