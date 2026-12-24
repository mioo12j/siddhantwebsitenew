// node enc.js <inDir> <outDir> <q> [width] [step]   PNG+alpha -> WebP+alpha, skips frames already done
const sharp=require('work/npm/node_modules/sharp'),fs=require('fs'),p=require('path');
const [,,I,O,q='62',W='0',step='1']=process.argv; fs.mkdirSync(O,{recursive:true});
(async()=>{ sharp.concurrency(1); const f=fs.readdirSync(I).filter(x=>/^\d+\.png$/.test(x)).sort().filter((x,i)=>parseInt(x)%+step===0); let n=0,b=0; const go=async()=>{ while(f.length){ const x=f.shift(),o=p.join(O,x.replace('.png','.webp')); const s=p.join(I,x); if(fs.existsSync(o)&&fs.statSync(o).mtimeMs>fs.statSync(s).mtimeMs){b+=fs.statSync(o).size;n++;continue}
 try{ let im=sharp(s); if(+W)im=im.resize({width:+W,kernel:'lanczos3'}); const r=await im.webp({quality:+q,alphaQuality:72,effort:5,smartSubsample:true}).toFile(o); b+=r.size;n++ }catch(e){console.log(x,e.message)} } };
 await Promise.all([go(),go(),go()]); console.log(O,n,'frames',(b/1024).toFixed(0)+' KB','avg',(b/1024/n).toFixed(1)+' KB') })();
