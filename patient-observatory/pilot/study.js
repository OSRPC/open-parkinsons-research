// Included by the separately configured server only. Never imported by the offline diary.
add(`account|Study account|Account dello studio|Cuenta del estudio
studyPrivacy|This pilot links your diary to a random number. Your email provider handles your address. The operator uses a separate keyed email reference for access. Records are pseudonymous. Read the notice before joining.|Il diario è associato a un numero casuale. Il fornitore di posta gestisce l’indirizzo. Per l’accesso il gestore usa un riferimento separato derivato dall’email con una chiave. I dati sono pseudonimizzati. Leggi l’informativa prima di aderire.|El diario se asocia a un número aleatorio. El proveedor de correo procesa tu dirección. Para el acceso se usa una referencia separada derivada del correo con una clave. Los datos están seudonimizados. Lee el aviso antes de participar.
email|Email address|Indirizzo email|Correo electrónico
signin|Get a sign-in link|Ricevi un link di accesso|Recibir un enlace de acceso
notice|Read the participant notice|Leggi l’informativa|Leer el aviso para participantes
welcome|Join or return by email|Accedi o registrati con l’email|Accede o regístrate por correo
confirmLink|Continue with this email|Continua con questa email|Continuar con este correo
ack|I requested this link, read the notice and consent to storing my diary on this study server.|Ho richiesto questo link, ho letto l’informativa e acconsento all’archiviazione del mio diario sul server dello studio.|Solicité este enlace, leí el aviso y doy mi consentimiento para guardar mi diario en el servidor del estudio.
sent|Use the newest link in this same browser within ten minutes. It works once.|Apri il link più recente nello stesso browser entro dieci minuti. Vale una sola volta.|Abre el enlace más reciente en este mismo navegador en diez minutos. Es de un solo uso.
signErr|Could not sign in. Check the email address or request a new link later.|Accesso non riuscito. Controlla l’indirizzo o richiedi un nuovo link più tardi.|No se pudo acceder. Comprueba el correo o solicita otro enlace más tarde.
syncError|The change could not be confirmed. Reopen your account before retrying.|Impossibile confermare la modifica. Riapri l’account prima di riprovare.|No se pudo confirmar el cambio. Vuelve a abrir tu cuenta antes de intentarlo de nuevo.
groupReal|Only released group totals are shown. Researchers compare the same participants at the start and end of a four-week period.|Sono mostrati solo dati di gruppo pubblicati. Il confronto riguarda gli stessi partecipanti all’inizio e alla fine di quattro settimane.|Se muestran solo datos de grupo publicados. Se compara a los mismos participantes al principio y al final de cuatro semanas.
small|No group figures available. Small groups and rare answers are withheld.|Dati non disponibili. I gruppi piccoli e le risposte rare restano riservati.|No hay cifras disponibles. Se ocultan grupos pequeños y respuestas poco frecuentes.
priorReal|This choice is stored with your diary. Only volunteers who opt in contribute to future group reports.|La scelta viene salvata nel diario. Solo chi aderisce contribuisce ai prossimi rapporti di gruppo.|La elección se guarda en tu diario. Solo se incluye en futuros informes si das tu consentimiento.
votes|Research priorities among respondents|Priorità di ricerca dei partecipanti|Prioridades de los participantes
optIn|Include my diary in group reports|Includi il diario nei rapporti di gruppo|Incluir mi diario en informes de grupo
optOut|Stop sharing for future reports|Escludimi dai prossimi rapporti|Excluirme de futuros informes
notSharing|Your diary is excluded from group reports.|Il tuo diario è escluso dai rapporti di gruppo.|Tu diario está excluido de los informes de grupo.
sharing|Your diary contributes to group reports.|Il tuo diario contribuisce ai rapporti di gruppo.|Tu diario contribuye a los informes de grupo.
offer|I agree to include my past and future answers and research priority in group statistics. I can withdraw at any time. Already released totals remain.|Acconsento all’uso delle risposte passate e future e della mia priorità nelle statistiche di gruppo. Posso ritirarmi in ogni momento. I totali già pubblicati restano.|Acepto incluir mis respuestas anteriores y futuras y mi prioridad en estadísticas de grupo. Puedo retirarme en cualquier momento. Los totales ya publicados se conservan.
leave|Delete study account|Elimina account dello studio|Eliminar cuenta del estudio
leaveText|Delete my account and my diary from the active service? Published totals and downloaded files will remain.|Eliminare account e diario dal servizio attivo? I totali pubblicati e i file scaricati resteranno.|¿Eliminar mi cuenta y diario del servicio activo? Los totales publicados y archivos descargados se conservarán.
limit|For privacy, save your answers promptly. The session closes after 10 minutes without contacting the service or after 30 minutes in total. Reloading requires a new link.|Per sicurezza salva subito le risposte. La sessione termina dopo 10 minuti senza contattare il servizio o dopo 30 minuti in tutto. Per ricaricare serve un nuovo link.|Guarda tus respuestas pronto. La sesión termina tras 10 minutos sin contacto con el servicio o 30 minutos en total. Al recargar se necesita un enlace nuevo.
expired|This session closed. Request another link to continue. Unsaved answers were cleared.|Sessione terminata. Richiedi un altro link per continuare. Le risposte non salvate sono state cancellate.|Sesión cerrada. Solicita otro enlace para continuar. Se borraron las respuestas sin guardar.
logoutErr|This tab was cleared. The service could not confirm sign-out. Close all study tabs on this device.|I dati della scheda sono stati cancellati. Il servizio non ha confermato la disconnessione. Chiudi tutte le schede dello studio su questo dispositivo.|Se borraron los datos de esta pestaña. El servicio no confirmó el cierre de sesión. Cierra todas las pestañas del estudio en este dispositivo.
signout|Sign out|Esci|Salir
`);
let generation=0,expires=0;
let token=location.hash.slice(8),rev='',sharing=false,sent=false,autolock;
if(!/^#access=[A-Za-z0-9_-]{43}$/.test(location.hash))token='';
if(location.hash)history.replaceState(null,'','/');
const info=()=>ext('/notice',t('notice'));
function loginView(){
 return `<h2>${t('welcome')}</h2><div class="stack space">
 <p>${t('studyPrivacy')}</p><p>${info()}</p><p class="sub">${t('limit')}</p>
 ${token?`<form class="stack" id="confirmLink"><label class="boxcheck"><input id="ack" type="checkbox" required>${t('ack')}</label>
 <button class="primary" type="submit">${t('confirmLink')}</button></form>`:
 `${sent?'<p class="notice">'+t('sent')+'</p>':''}
 <form class="stack" id="link"><label>${t('email')}<input class="block" type="email" autocomplete="email" maxlength="254" required id="email"></label>
 <button class="primary" type="submit">${t('signin')}</button></form>`}</div>`
}
async function api(name,payload){
 const start=Date.now(),currentGeneration=generation;
 const r=await fetch('/api/'+name,{method:payload?'POST':'GET',credentials:'same-origin',cache:'no-store',redirect:'error',
  headers:payload?{'Content-Type':'application/json','X-OPR':'1'}:{},body:payload?JSON.stringify(payload):undefined});
 if(r.status===401&&session){signOff();message('expired')}
 if(!r.ok)throw Error(String(r.status));
 const d=await r.json();
 if(currentGeneration!==generation)throw Error('Session closed');
 if(d.ttl!==undefined)arm(start,d.ttl);
 return d
}
function studyBox(){
 if(!session)return showHelp();
 popup('account',`<p>${info()}</p><p>${t(sharing?'sharing':'notSharing')}</p>
 <div class="list">${sharing?op('optOut','optOut','outline'):op('optIn','optIn','outline')}
 ${op('csv','csv','outline')+op('signout','signout','primary')+op('leave','leave','danger')}</div>`)
}
function signOff(){
 generation++;clearTimeout(autolock);expires=0;resetView();session=false;study=null;sharing=false;rev=token='';sent=false;paint()
}
async function studyAction(key){
 try{
  if(key==='optIn')popup('optIn',`<p>${info()}</p><form id="sharing" class="stack"><label class="boxcheck"><input type="checkbox" required>${t('offer')}</label><button class="primary" type="submit">${t('yes')}</button></form>`);
  if(key==='optOut')await setSharing(false);
  if(key==='signout'){signOff();try{await api('logout',{})}catch{message('logoutErr')}}
  if(key==='leave')confirmBox('leaveText','removeAccount','confirmErase',true);
  if(key==='removeAccount'){await api('delete',{rev});signOff()}
 }catch{message('syncError')}
}
async function setSharing(share){
 const d=await api('sharing',{rev,share,notice:NOTICE});rev=d.rev;sharing=d.share;studyBox()
}
async function updateStudy(next){
 const d=await api('diary',{...next,rev});rev=d.rev;
}
async function studyForm(id){
 if(id==='sharing'){try{await setSharing(true)}catch{message('syncError')}return}
 try{
  if(id==='link'){
   await api('link',{email:$('#email').value.trim(),notice:NOTICE});
   sent=true;paint(true)
  }else if(id==='confirmLink'){
   await api('confirm',{token,consent:$('#ack').checked,notice:NOTICE});
   token='';await readMine()
  }
 }catch{token='';paint();message('signErr')}
}
async function readMine(){
 const r=await api('diary');
 diary=validate(r.entry);rev=r.rev;sharing=r.share;study=r.report;session=true;
 navigateWeek(last);paint()
}
function arm(start,ttl){
 clearTimeout(autolock);
 expires=start+1000*ttl;
 const delay=expires-Date.now();
 if(!Number.isFinite(delay)||delay<=0||ttl>600){signOff();throw Error('Session closed')}
 autolock=setTimeout(expire,delay)
}
function expire(){
 if(session){signOff();message('expired')}
}
document.addEventListener('visibilitychange',()=>{if(session&&Date.now()>=expires)expire()});
window.addEventListener('pagehide',()=>{if(session)signOff();else generation++});
// A fresh document must never display health information just because it inherited a cookie.
paint();
