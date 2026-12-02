// Presentation regressions: citation ownership, stale previews and mobile controls.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const nodes = new Map();
function node(id) {
  if (!nodes.has(id)) nodes.set(id, {innerHTML:'',hidden:false,dataset:{},attrs:{},
    setAttribute(k,v){this.attrs[k]=v;}, addEventListener(k,f){this[k]=f;},
    focus(){this.focused=true;},scrollIntoView(){this.scrolled=true;},
    dispatchEvent(e){this.dispatched=e.type;}});
  return nodes.get(id);
}
const classes=new Set(), requests=[]; let init, resets=0;
const context=vm.createContext({
  document:{getElementById:node,querySelectorAll:()=>[],querySelector:()=>node('grid'),
    createElement:type=>({type,append(...children){this.children=children;}}),
    addEventListener(type,fn){if(type==='DOMContentLoaded')init=fn;},
    body:{dataset:{},classList:{remove:x=>classes.delete(x),toggle(x,on){const yes=on??!classes.has(x);yes?classes.add(x):classes.delete(x);return yes;}}}},
  matchMedia:()=>({matches:true}),Event:class{constructor(type){this.type=type;}},
  sourceCard:s=>'<article id="citation-'+s.citation+'">'+s.title+'</article>',
  refLabel:d=>d.reference_label,availabilityName:x=>x,sourceURL:x=>x,
  api:path=>new Promise((resolve,reject)=>requests.push({path,resolve,reject})),
  Conversations:{reset(){resets++;}}
});
vm.runInContext(fs.readFileSync(require.resolve('../web/desk.js'),'utf8'),context);
const desk=vm.runInContext('Desk',context);init();
(async()=>{
  let wrapper;node('grid').before=d=>{wrapper=d;};
  desk.organiseSources({mode:'evidence',sources:[]});assert.equal(wrapper,undefined);
  desk.organiseSources({mode:'generate',claims:[],sources:[]});assert.equal(wrapper,undefined);
  desk.organiseSources({mode:'generate',claims:[{}],sources:[{}]});
  assert.equal(wrapper.type,'details');assert.equal(wrapper.children[0].textContent,'All source excerpts (1)');
  assert.equal(wrapper.children[1],node('grid'));
  const older=[{citation:'S1',title:'Earlier source'}],latest=[{citation:'S1',title:'Latest source'}];
  desk.sources({sources:latest});desk.citation('S1',older);
  assert.match(node('desk-evidence').innerHTML,/Earlier source/);
  desk.citation('S1',latest);assert.match(node('desk-evidence').innerHTML,/Latest source/);
  assert.equal(desk.citation('S99',latest),false);
  desk.sources(null);assert.equal(node('desk-evidence').hidden,true);
  desk.setConversations([{id:'a"b',title:'<unsafe>'}],'a"b',true);
  assert.match(node('desk-thread-list').innerHTML,/&lt;unsafe&gt;/);
  assert.match(node('desk-thread-list').innerHTML,/a&quot;b/);
  node('desk-new-thread').click();assert.equal(resets,0);
  desk.setConversations([],'',false);classes.add('nav-open');node('desk-new-thread').click();
  assert.equal(resets,1);assert.equal(classes.has('nav-open'),false);assert(node('question').focused);
  const first=desk.previewDocument('old'),second=desk.previewDocument('new');
  const doc=(id)=>({document:{id,series:'UPI',reference_label:id,subject:id,availability:'converted'}});
  requests[1].resolve(doc('new'));await second;requests[0].resolve(doc('old'));await first;
  assert.match(node('desk-library-preview').innerHTML,/>new</);
  assert.doesNotMatch(node('desk-library-preview').innerHTML,/>old</);
  const pending=desk.previewDocument('late');desk.clearPreview();requests[2].resolve(doc('late'));await pending;
  assert.equal(node('desk-library-preview').hidden,true);
  const failure=desk.previewDocument('error');requests[3].reject(Error('<error>'));await failure;
  assert.match(node('desk-library-preview').innerHTML,/&lt;error&gt;/);
  const app=fs.readFileSync(require.resolve('../web/app.js'),'utf8');
  assert.match(app,/Desk\.citation\(citation\.dataset\.citation,lastResult\?\.sources \|\| \[\]\)/);
  console.log('Research Desk: scoped citations, escaped titles, busy guard, mobile close, stale previews and error states passed.');
})().catch(e=>{console.error(e);process.exitCode=1;});
