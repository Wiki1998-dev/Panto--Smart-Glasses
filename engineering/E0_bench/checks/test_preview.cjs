const fs=require('fs'),vm=require('vm'),assert=require('assert'),path=require('path');
const html=fs.readFileSync(path.join(__dirname,'..','Start.html'),'utf8'), js=html.split('<script>')[1].split('</script>')[0];
const firmware=fs.readFileSync(path.join(__dirname,'..','firmware','panto.py'),'utf8');
let nodes={},output='',connected=false;
for (let [,id] of html.matchAll(/ id="([^"]+)"/g)){
 const o=nodes[id]={style:{}};o.getContext=()=>({fillRect(){},fillText(t){o.rendered=t},drawImage(a){o.rendered=a.rendered}});
}
nodes.msg.value='HELLO PANTO';nodes.model.value='3';
const buttons=Array.from(html.matchAll(/data-text="([^"]+)"/g),a=>({dataset:{text:a[1]}}));
let link={click(){output=this.download}};nodes.left.toDataURL=()=>'data:image/png;base64,';
let t='',ids=[];
const server={getPrimaryService:async id=>{ids.push(id);return {getCharacteristic:async uuid=>{ids.push(uuid);return {
 writeValueWithResponse:async a=>{t=new TextDecoder().decode(a)},readValue:async()=>new DataView(new TextEncoder().encode('+'+t).buffer)
}}}}};
const dev={addEventListener(){},gatt:{connected:false,async connect(){this.connected=true;return server},disconnect(){this.connected=false}}};
const ctx={document:{getElementById:id=>nodes[id],querySelectorAll:()=>buttons,createElement:()=>link},navigator:{bluetooth:{requestDevice:async()=>dev}},window:{isSecureContext:true},TextEncoder,TextDecoder,setTimeout};
(async()=>{
 vm.runInNewContext(js,ctx);
 assert.equal(nodes.left.width,500);assert.equal(nodes.right.height,380);
 assert.equal(nodes.right.rendered,'HELLO PANTO');assert.equal(buttons.length,6);
 for(let b of buttons){b.onclick();assert.equal(nodes.left.rendered,b.dataset.text);assert.equal(nodes.right.rendered,b.dataset.text)}
 nodes.model.value='2';nodes.model.onchange();assert.equal(nodes.right.width,640);assert.equal(nodes.left.height,480);
 nodes.save.onclick();assert.equal(output,'Panto-640.png');
 nodes.reset.onclick();assert.equal(nodes.right.rendered,'');
 for(let m of ['','    ','é','a'.repeat(20)]){nodes.msg.value=m;assert.equal(nodes.preview.onclick(),false)}
 await nodes.connect.onclick();assert(!nodes.send.disabled);assert.equal(ids.length,3);
 for(let uuid of ids)assert(firmware.includes(uuid));
 nodes.msg.value='HELLO PANTO';await nodes.send.onclick();assert(nodes.radio.textContent.includes('matches'));
 nodes.dis.onclick();assert(nodes.send.disabled);
 console.log('PASS 6 caption samples, both display sizes, PNG action, clear, input limits, UUIDs, mocked send + readback, disconnect.');
 console.log('Node simulation only. Browser rendering, actual PNG pixels and Bluetooth hardware remain untested.');
})().catch(e=>{console.error(e);process.exitCode=1})
