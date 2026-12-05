# ADMIN PORTAL (F8): owner-only account + party management, still no server.
#  Authority is an ECDSA P-256 key pair. Only the PUBLIC half is in the game (public on GitHub, harmless).
#  The private half lives in D:\WOrk\LANTERNFALL-ADMIN-KEY.txt, outside the repo, and is never shipped.
#  Every command sent to a mate is signed with it; their game verifies the signature, the timestamp
#  and a one-time nonce before obeying. Without the key, F8 shows only a key prompt.

ADMIN_JS = r"""
/* ============================== ADMIN PORTAL (tools/patch_admin.py) ============================== */
const ADM={pub:{kty:'EC',crv:'P-256',x:'GD9jaalBZnyvz1MsrywJT21htEFJFZesxIpQNgAcMWw',y:'5YBtWB_bONSBPJ0wTLPYpDttktoyqIL6RddhZWA9kzU',ext:true},
 pubK:null,priv:null,seen:{},infT:0,infSig:'',KEY:'lanternfall_admin'};
const admB64=b=>btoa(String.fromCharCode(...new Uint8Array(b))),admBin=s=>Uint8Array.from(atob(s),c=>c.charCodeAt(0));
const ADMALG={name:'ECDSA',hash:'SHA-256'};
function admPub(){return ADM.pubK?Promise.resolve(ADM.pubK):crypto.subtle.importKey('jwk',ADM.pub,{name:'ECDSA',namedCurve:'P-256'},false,['verify']).then(k=>ADM.pubK=k)}
function admMsg(o){return new TextEncoder().encode([o.to,o.cmd,JSON.stringify(o.arg==null?null:o.arg),o.ts,o.n].join('|'))}
/* load a pasted key, prove it matches the public key in the game, keep it on this PC */
async function admUnlock(txt){const b64=String(txt||'').split(/\s+/).filter(s=>s.length>100)[0];if(!b64)throw new Error('That is not an admin key');
 let k;try{k=await crypto.subtle.importKey('pkcs8',admBin(b64),{name:'ECDSA',namedCurve:'P-256'},false,['sign'])}catch(e){throw new Error('That is not an admin key')}
 const t=new TextEncoder().encode('lanternfall-admin-check'),sig=await crypto.subtle.sign(ADMALG,k,t);
 if(!await crypto.subtle.verify(ADMALG,await admPub(),sig,t))throw new Error('Wrong key - it does not match this game');
 ADM.priv=k;try{localStorage.setItem(ADM.KEY,b64)}catch(e){}return true}
async function admBoot(){if(ADM.priv)return true;let s=null;try{s=localStorage.getItem(ADM.KEY)}catch(e){}if(!s)return false;try{return await admUnlock(s)}catch(e){return false}}

/* ---- what a command does to the account it lands on (yours or a mate's) ---- */
function admApply(cmd,arg){
 if(cmd==='settok')META.tokens=Math.max(0,Math.floor(+arg||0));
 else if(cmd==='addtok')META.tokens=Math.max(0,META.tokens+Math.floor(+arg||0));
 else if(cmd==='pass')META.pass=arg?1:0;
 else if(cmd==='wipecos'){META.owned={};META.eq=Object.assign({},STOCK);META.loads=[null,null,null,null]}
 else if(cmd==='wipeall'){META=freshMeta();try{localStorage.removeItem('lanternfall_ch')}catch(e){}}
 else return;
 EQL=mkLook(META.eq);if(PL)try{PL.look=EQL}catch(e){}saveMeta();admInf(true)}
const ADMSAY={settok:a=>'TOKENS SET TO '+a,addtok:a=>(a<0?'':'+')+a+' TOKENS',pass:a=>a?'TOKEN PASS GRANTED':'TOKEN PASS REMOVED',wipecos:()=>'COSMETICS WIPED',wipeall:()=>'ACCOUNT WIPED',kick:()=>'KICKED BY THE ADMIN'};

/* ---- sending / receiving signed commands ---- */
async function admSend(to,cmd,arg){if(!ADM.priv)return;if(to==='me'){admApply(cmd,arg);toast('ADMIN: '+ADMSAY[cmd](arg),'#ff9ad0',2);admRender();return}
 const o={t:'adm',to,cmd,arg:arg==null?null:arg,ts:Date.now(),n:Math.random().toString(36).slice(2)+Date.now().toString(36)};
 o.sig=admB64(await crypto.subtle.sign(ADMALG,ADM.priv,admMsg(o)));netSend(o);
 if(cmd==='kick'&&NET.role==='host'){const c=NET.conns.find(x=>x.peer===to);if(c)setTimeout(()=>{try{c.close()}catch(e){}},400)}}
async function admRecv(d){if(!NET.peer||d.to!==NET.peer.id||!ADMSAY[d.cmd])return;
 if(typeof d.ts!=='number'||Math.abs(Date.now()-d.ts)>120000||!d.n||ADM.seen[d.n])return;
 let ok=false;try{ok=await crypto.subtle.verify(ADMALG,await admPub(),admBin(d.sig),admMsg(d))}catch(e){}
 if(!ok||ADM.seen[d.n])return;ADM.seen[d.n]=1;
 toast('ADMIN: '+ADMSAY[d.cmd](d.arg),'#ff9ad0',3);if(d.cmd==='kick'){netLeave();return}admApply(d.cmd,d.arg)}

/* ---- every player reports a small account summary so the admin can see it ---- */
function admInf(force){if(!NET.on)return;const o={tok:META.tokens,pass:META.pass?1:0,own:Object.keys(META.owned||{}).length},s=JSON.stringify(o);
 if(!force&&s===ADM.infSig)return;ADM.infSig=s;netSend(Object.assign({t:'inf'},o))}
{const o=netRecv;netRecv=function(d,c){if(d&&(d.t==='inf'||d.t==='adm')){if(NET.role==='host')netSend(d,c);const id=d.from||c.peer;
  if(d.t==='inf'){if(id!==(NET.peer&&NET.peer.id)){const q=peerOf(id);q.tok=d.tok;q.pass=d.pass;q.own=d.own;admRender()}}else admRecv(d);return}
 if(d&&d.t==='hi')ADM.infSig='';return o(d,c)}}
setInterval(()=>admInf(false),2000);
{const o=coopList;coopList=function(){o();admRender()}}

/* ---- the panel ---- */
function admEsc(s){return String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'})[c])}
function admRow(id,name,tok,pass,own,me){return '<div class="ar"><div><b2>'+admEsc(name)+'</b2>'+(me?' (YOU)':'')+'<br><span class="dim">'+(tok==null?'...':Number(tok).toLocaleString('en-US'))+' TOKENS  -  '+(pass?'PASS ON':'NO PASS')+'  -  '+(own==null?'?':own)+' ITEMS</span></div>'+
 '<div class="row"><input data-id="'+id+'" class="amt" placeholder="AMOUNT"><button data-id="'+id+'" data-c="settok">SET</button><button data-id="'+id+'" data-c="addtok">ADD</button></div>'+
 '<div class="row"><button class="g" data-id="'+id+'" data-c="pass" data-a="'+(pass?0:1)+'">'+(pass?'REMOVE PASS':'GIVE PASS')+'</button><button class="r" data-id="'+id+'" data-c="wipecos">WIPE SKINS</button></div>'+
 '<div class="row"><button class="r" data-id="'+id+'" data-c="wipeall">WIPE ACCOUNT</button>'+(me?'':'<button class="r" data-id="'+id+'" data-c="kick">KICK</button>')+'</div></div>'}
function admRender(){const P=document.getElementById('adm');if(!P||P.style.display==='none')return;const B=document.getElementById('admBody');if(!B)return;
 if(!ADM.priv){B.innerHTML='<div class="dim">Owner only. Paste the admin key from LANTERNFALL-ADMIN-KEY.txt. It stays on this PC.</div><textarea id="admKey" rows="3" placeholder="ADMIN KEY"></textarea><button id="admGo">UNLOCK</button><div id="admErr" class="err"></div>';
  document.getElementById('admKey').addEventListener('keydown',e=>e.stopPropagation());
  document.getElementById('admGo').onclick=async()=>{try{await admUnlock(document.getElementById('admKey').value);admRender()}catch(e){document.getElementById('admErr').textContent=e.message}};return}
 let h=admRow('me',NET.name||'WREN',META.tokens,META.pass,Object.keys(META.owned||{}).length,true);
 const ids=Object.keys(NET.peers);h+='<div class="dim">PARTY</div>'+(ids.length?ids.map(id=>{const q=NET.peers[id];return admRow(id,q.name,q.tok,q.pass,q.own,false)}).join(''):'<div class="dim">Nobody connected. Host or join a lobby (O) and your mates show up here.</div>');
 h+='<button class="g" id="admLock">FORGET KEY ON THIS PC</button>';B.innerHTML=h;
 for(const i of B.querySelectorAll('input'))i.addEventListener('keydown',e=>e.stopPropagation());
 document.getElementById('admLock').onclick=()=>{ADM.priv=null;try{localStorage.removeItem(ADM.KEY)}catch(e){}admRender()};
 for(const b of B.querySelectorAll('button[data-c]'))b.onclick=()=>{const id=b.dataset.id,c=b.dataset.c,who=id==='me'?'YOUR':((NET.peers[id]||{}).name||'MATE')+"'S";let a=null;
  if(c==='settok'||c==='addtok'){const v=B.querySelector('input.amt[data-id="'+id+'"]').value.replace(/[, ]/g,'');if(!/^-?\d+$/.test(v)){toast('TYPE A WHOLE NUMBER','#ff8a8a',1.5);return}a=+v}
  else if(c==='pass')a=+b.dataset.a;
  else if(c==='wipecos'&&!confirm('Wipe '+who+' skins and cosmetics back to stock? Tokens and progress stay. This cannot be undone.'))return;
  else if(c==='wipeall'&&prompt('Wipe '+who+' WHOLE account: tokens, skins, chapters, everything. This cannot be undone.\nType WIPE to confirm.')!=='WIPE')return;
  else if(c==='kick'&&!confirm('Kick '+who.slice(0,-2)+' from the lobby?'))return;
  admSend(id,c,a)}}
function admPanel(){let P=document.getElementById('adm');if(P){P.style.display=P.style.display==='none'?'flex':'none';admBoot().then(admRender);return}
 P=document.createElement('div');P.id='adm';
 P.innerHTML='<style>#adm{position:fixed;left:16px;top:16px;z-index:51;width:330px;max-height:calc(100vh - 32px);overflow:auto;background:#140e1c;border:2px solid #5a2a48;color:#fff2c8;font:600 12px/1.5 ui-monospace,Consolas,monospace;padding:14px;display:flex;flex-direction:column;gap:8px;box-shadow:0 0 40px rgba(0,0,0,.6)}#adm>b{letter-spacing:.3em;color:#ff9ad0}#adm b2{color:#ffd27a;font-weight:800}#adm #admBody{display:flex;flex-direction:column;gap:8px}#adm input,#adm textarea{background:#0a0710;border:1px solid #3a2a40;color:#fff2c8;font:inherit;padding:6px;min-width:0;flex:1}#adm button{background:#ffd27a;color:#2a1408;border:0;font:inherit;font-weight:800;padding:6px 8px;cursor:pointer;letter-spacing:.06em;flex:1}#adm button.g{background:#3a2a40;color:#fff2c8}#adm button.r{background:#6a2030;color:#ffd0d0}#adm .row{display:flex;gap:6px}#adm .ar{border:1px solid #3a2a40;padding:8px;display:flex;flex-direction:column;gap:6px}#adm .dim{color:#a8885a}#adm .err{color:#ff8a8a}</style>'+
 '<b>ADMIN</b><div id="admBody"></div><div class="dim">F8 closes this.</div>';
 document.body.appendChild(P);admBoot().then(admRender)}
addEventListener('keydown',e=>{if(e.code==='F8'){e.preventDefault();admPanel()}});
"""


def apply(rep):
    rep("\nlet hudTok=0;", "\n" + ADMIN_JS + "\nlet hudTok=0;", 'admin block')
