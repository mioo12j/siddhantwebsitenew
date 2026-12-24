// the small paper objects inside the sentence on the homepage: trimmed to their own edges
const sharp=require('work/npm/node_modules/sharp'); const S='work/',O='site/assets/still/';
(async()=>{ for(const [src,out] of [['frames/walk2/0000.png','i-robot'],['shots/emblem.png','i-emblem']]){ const {data,info}=await sharp(S+src).ensureAlpha().trim({threshold:8}).toBuffer({resolveWithObject:true}); const r=await sharp(data).resize({height:300}).webp({quality:82,alphaQuality:88}).toFile(O+out+'.webp'); console.log(out,info.width,info.height,r.width,r.height,r.size) } })();
