const assert=require('node:assert/strict');
const fs=require('node:fs');
const vm=require('node:vm');
const elements=new Map();
function $(id){if(!elements.has(id))elements.set(id,{value:'',innerHTML:'',textContent:'',listeners:{},addEventListener(type,fn){this.listeners[type]=fn;}});return elements.get(id);}
const escape=value=>String(value??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
let state={settings:{enabled:true,interval_hours:12},sources:[],documents:[],schedule_note:'While app runs'};
const errors=[];
let checks=0,checkGate=null,apiError=false;
const context=vm.createContext({$,Date,esc:escape,sourceURL:x=>x,setInterval(){},setTimeout(){},showError:x=>errors.push(x),api:async(path,payload)=>{
  if(apiError)throw Error('Server unavailable');
  if(path==='/api/monitor/check'){checks++;if(checkGate)await checkGate;state.last_run={status:'running'};return {started:true};}
  if(payload)state.settings=payload;return state;
}});
vm.runInContext(fs.readFileSync(require.resolve('../web/monitor.js'),'utf8'),context);
async function refresh(){await vm.runInContext('SourceMonitor.refresh()',context);}
(async()=>{
  await refresh();assert($('#monitor-documents').innerHTML.includes('No verified listing records'));
  assert.equal($('#monitor-failure').hidden,true);
  state.last_run={status:'failed'};state.sources=[{product:'upi',label:'UPI',url:'https://www.npci.org.in/circulars/upi',error:'HTTP 403'}];
  await refresh();assert.equal($('#monitor-failure').hidden,false);assert.match($('#monitor-failure').textContent,/Previously discovered listings/);
  assert.match($('#monitor-failure').textContent,/NPCI denied automated access/);assert.equal($('#monitor-manual').hidden,false);
  assert.match($('#monitor-state').textContent,/Could not verify listings/);
  state.last_run={status:'completed'};state.sources[0].error='';await refresh();assert.equal($('#monitor-failure').hidden,true);
  assert.equal($('#monitor-manual').hidden,true);
  state.documents=[{key:'upi:1',title:'Unsafe <script>x</script>',product:'upi',event:'new_listing',availability:'unavailable',listing_url:'https://www.npci.org.in/circulars/upi'}];
  await refresh();assert($('#monitor-documents').innerHTML.includes('&lt;script&gt;'));assert(!$('#monitor-documents').innerHTML.includes('data-monitor-download'));
  assert.match($('#monitor-documents').innerHTML,/UPI · New listing/);
  assert.match($('#monitor-documents').innerHTML,/Last verified: Never/);
  state.documents[0].availability='public_pdf';state.documents[0].section='cancelled';await refresh();
  assert(!$('#monitor-documents').innerHTML.includes('data-monitor-download'));assert(!$('#monitor-documents').innerHTML.includes('data-monitor-analyse'));
  assert.match($('#monitor-documents').innerHTML,/Withdrawn by NPCI/);
  state.documents[0].section='consolidated';state.documents[0].analysis={status:'completed',findings:[{statement:'Unsafe <script>',quote:'Quote <b> tags',page:1}]};await refresh();
  assert.match($('#monitor-documents').innerHTML,/Dated compilation/);assert.match($('#monitor-documents').innerHTML,/data-monitor-analyse/);
  assert.match($('#monitor-documents').innerHTML,/Unsafe &lt;script&gt;/);
  state.withdrawal_identity_review=[{old_title:'Old <title>',withdrawn_title:'Withdrawn subject',old_year:'2023-24',withdrawn_year:'FY 24-25',withdrawn_key:'upi:1'}];await refresh();
  assert.equal($('#monitor-identity-review').hidden,false);assert.match($('#monitor-identity-review').innerHTML,/remain searchable/);assert.match($('#monitor-identity-review').innerHTML,/Old &lt;title&gt;/);
  state.withdrawal_identity_review=[];await refresh();assert.equal($('#monitor-identity-review').hidden,true);
  $('#monitor-section').value='cancelled';$('#monitor-section').listeners.input();assert.match($('#monitor-documents').innerHTML,/No listings match/);
  $('#monitor-section').value='';
  $('#monitor-query').value='missing';$('#monitor-query').listeners.input();assert($('#monitor-documents').innerHTML.includes('No listings match'));
  $('#monitor-interval').value='24';$('#monitor-interval').listeners.input();await refresh();assert.equal($('#monitor-interval').value,'24');
  await $('#monitor-settings').onsubmit({preventDefault(){}});assert.equal(state.settings.interval_hours,24);
  assert.deepEqual(errors,[]);
  let release;checkGate=new Promise(resolve=>{release=resolve;});
  const first=$('#monitor-check').onclick();assert.equal($('#monitor-check').disabled,true);
  await $('#monitor-check').onclick();assert.equal(checks,1);release();await first;
  assert.equal($('#monitor-check').disabled,true);assert.match($('#monitor-state').textContent,/Checking official listings/);
  state.last_run={status:'completed'};await refresh();assert.equal($('#monitor-check').disabled,false);
  apiError=true;await $('#monitor-check').onclick();assert.equal($('#monitor-check').disabled,false);
  assert.match($('#monitor-state').textContent,/Status unavailable/);
  apiError=false;await refresh();assert.match($('#monitor-state').textContent,/Completed/);
  console.log('Monitor UI: blocked/recovered checks, timestamps, manual intake, duplicate checks, API outage, escaping and schedule persistence passed.');
})().catch(error=>{console.error(error);process.exitCode=1;});
