const abre=require('./pagina.js'),fs=require('fs'),D=__dirname+'/../mod/images/padaria/',T=process.argv[2];fs.mkdirSync(D,{recursive:true});fs.mkdirSync(T,{recursive:true});
(async()=>{const{b,png}=await abre(['motor.js','miolo.js','cenario.js']);const q=(process.argv[3]||'parede,prateleiras,balcao,chao,frente,luz,feixe,escuro,tv,poeira').split(',');
for(const n of q){if(n==='tv')for(let f=0;f<4;f++)await png(`(f)=>tv(f)`,f,`${T}/tv${f}.png`);else if(n==='poeira')for(let f=0;f<12;f++)await png(`(f)=>poeira(f)`,f,`${T}/po${f}.png`);else await png(`()=>${n}()`,0,D+n+'.png')}await b.close()})()
