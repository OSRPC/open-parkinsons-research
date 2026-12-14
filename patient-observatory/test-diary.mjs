// Node 22+ with no extra packages. These checks use fake storage and a mock browser.
import { readFileSync } from 'node:fs';
import { strict as assert } from 'node:assert';
import test from 'node:test';

const read = name => readFileSync(new URL(name, import.meta.url),'utf8');
const page = read('index.html');
const script = page.split('<script>')[1].split('</script>')[0];
const AsyncFunction = Object.getPrototypeOf(async function(){}).constructor;

function execute(source, checks) {
 const nodes=new Map(), records=new Map();
 const document={
  documentElement:{style:{}},
  addEventListener(){},
  querySelector(key){
   if(!nodes.has(key))nodes.set(key,{
    addEventListener(){},focus(){},getBoundingClientRect(){return {top:0}},
    close(){this.open=false},showModal(){this.open=true}
   });
   return nodes.get(key)
  }
 };
 const window={addEventListener(){}};
 const storage={getItem:k=>records.get(k)??null,setItem:(k,v)=>records.set(k,v),removeItem:k=>records.delete(k)};
 const run=new AsyncFunction('document','window','localStorage','assert','location','history','fetch',
                             source+'\n'+checks);
 return run(document,window,storage,assert,{hash:'#access='+'a'.repeat(43)},{replaceState(){}},
            async()=>{throw Error('Unexpected network request')})
}

test('Offline version has no sign-in, server connection or external scripts',async()=>{
 assert.match(page,/connect-src 'none'/);
 assert.doesNotMatch(page,/<script [^>]*src=|<iframe|fetch\(|XMLHttpRequest|navigator\.sendBeacon/);
 await execute(script,`
  assert.equal(SERVICE,false);
  assert.equal(weeks().length,0);
  assert.equal(new Date(last).getUTCDay(),0);
  for(lang=0;lang<3;lang++){
   step=0;paint();
   for(step=0;step<8;step++)assert.ok(checkIn().includes(t('q'+step)));
   assert.ok(community().includes(t('sampleOnly')));
   for(qi=0;qi<4;qi++){chosen[qi]=correct[qi];assert.ok(quiz().includes(t('good')))}
   assert.ok(quiz().includes('4 / 4'));
   assert.ok(trends().includes(t('emptyTitle')));
   for(const v of Object.values(words))assert.ok(v[lang]?.length);
  }
 `)
});

test('Zero, skip, editing, paired weeks, priority, delete and draft isolation',async()=>{
 await execute(script,`
  await go('pick:0');await go('next');await go('skip');
  assert.deepEqual(current().slice(0,2),[0,null]);
  assert.equal(weeks().length,0);
  await go('review');await go('save');
  await go('edit:2');await go('pick:7');await go('review');await go('save');
  assert.equal(diary.weeks[last][2],7);
  const first=shift(last,-21);navigateWeek(first);
  await go('pick:2');await go('review');await go('save');
  assert.equal(weeks().length,2);
  assert.ok(trends().includes(t('fewer')));
  sym=1;assert.equal(personalPair(first,last),'');
  await go('prior:0');assert.equal(diary.priority,0);
  assert.equal(readDevice(),null);
  await go('removeWeek');assert.deepEqual(weeks(),[last]);
  await go('eraseNow');assert.equal(isEmpty(),true);
  for(const invalid of [[0],[9,0,0,0,0,0,0,0],Array(8).fill(null),Array(8).fill(false)])
    assert.throws(()=>validate({weeks:{[last]:invalid},priority:null}));
 `)
});

test('Encrypted recovery, incorrect passphrase, tamper and stale-write checks',async()=>{
 await execute(script,`
  const p='only synthetic data',s=rand(16),k=await derive(p,s);
  const sample={weeks:{[last]:[0,1,2,3,null,5,6,7]},priority:1};
  const raw=await seal(k,s,sample);
  assert.ok(!raw.includes(last));
  writeDevice(raw);assert.deepEqual((await unseal(readDevice(),p)).d,sample);
  await assert.rejects(unseal(raw,'wrong password'));
  const corrupt=JSON.parse(raw),bytes=decode(corrupt.data);bytes[0]^=1;corrupt.data=b64(bytes);
  await assert.rejects(unseal(JSON.stringify(corrupt),p));
  localStorage.setItem(KEY,'changed');
  assert.throws(()=>writeDevice(raw),/outdated/);
 `)
});

test('Separate portal client compiles, keeps reports out of the login view and hides absent groups', async()=>{
 const server=script.replace('const SERVICE = false;', 'const SERVICE = true;')+
     '\nconst NOTICE="test";\n'+read('pilot/study.js');
 await execute(server,`
  assert.equal($('#tabs').hidden,true);
  assert.ok($('#screen').innerHTML.includes(t('ack')));
  for(lang=0;lang<3;lang++){
   session=true;study=null;paint();studyBox();
   assert.ok(dialog.innerHTML.includes(t('notSharing')));
   assert.ok(community().includes(t('small')));
   assert.ok(!community().includes(t('sampleOnly')));
   study={end:last,groups:[{n:40,p:[25,50,25]}],priorities:null};
   assert.ok(community().includes('50%'));
   signOff();assert.ok(loginView().includes(t('signin')));
   assert.equal(study,null);
  }
 `)
});

