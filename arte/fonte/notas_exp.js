const abre=require('./pagina.js'),fs=require('fs'),T=process.argv[2];fs.mkdirSync(T,{recursive:true});(async()=>{const{b,png}=await abre(['motor.js','notas.js']);
for(let i=0;i<4;i++){for(const m of['nota','static','press'])await png(`([i,m])=>seta(i,m)`,[i,m],`${T}/lm_${m}${i}.png`);for(let f=0;f<4;f++)await png(`([i,f])=>seta(i,'confirm',f,224)`,[i,f],`${T}/lm_confirm${i}_${f}.png`)}
await png(`()=>rabo()`,0,T+'/lm_rabo.png');await png(`()=>mascaras()`,0,T+'/mascaras.png');await b.close()})()
