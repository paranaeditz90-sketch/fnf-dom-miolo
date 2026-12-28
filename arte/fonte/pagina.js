// abre o Chromium e devolve uma pagina com os scripts de desenho carregados
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
module.exports=async(arqs=['motor.js','bicho.js'])=>{const b=await chromium.launch(),p=await b.newPage();p.on('pageerror',e=>console.log('ERRO',e.message));p.on('console',m=>console.log('[pag]',m.text()));
  await p.goto('about:blank');await p.addScriptTag({content:'globalThis.PELE_JSON='+(fs.existsSync(path.join(__dirname,'pele.json'))?fs.readFileSync(path.join(__dirname,'pele.json'),'utf8'):'{}')});await p.addScriptTag({content:arqs.map(a=>fs.readFileSync(path.join(__dirname,a),'utf8')).join('\n')});
  const png=async(fn,arg,saida)=>{const s=await p.evaluate(`(async()=>{const c=await (${fn})(${JSON.stringify(arg)});const b=await c.convertToBlob({type:'image/png'});const u=new Uint8Array(await b.arrayBuffer());let s='';for(let i=0;i<u.length;i+=32768)s+=String.fromCharCode.apply(null,u.subarray(i,i+32768));return btoa(s)})()`);const B=Buffer.from(s,'base64');if(saida)fs.writeFileSync(saida,B);return B};
  return{b,p,png}};
