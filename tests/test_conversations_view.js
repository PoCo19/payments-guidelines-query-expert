const assert=require('node:assert/strict');
const fs=require('node:fs');
const vm=require('node:vm');
const ResearchView=require('../web/research_view.js');
const elements=new Map();
function $(id){if(!elements.has(id))elements.set(id,{value:'',innerHTML:'',textContent:'',hidden:false,disabled:false,
  addEventListener(type,fn){this[type]=fn;},scrollIntoView(){this.scrolled=true;},focus(){this.focused=true;}});return elements.get(id);}
const thread={id:'thread-a',title:'Saved discussion',revision:1,turns:[{
  id:'one',ordinal:1,status:'completed',request:{query:'First question'},result:{warnings:[],
    sources:[{citation:'S1',document_id:'doc-1',title:'Circular'}],
    retrieval_trace:{query_plan:{},aspect_coverage:[],evidence_map:[]},
    coverage_check:{status:'issues_flagged',findings:[{kind:'possible_omission',reason:'Check the qualification.',quotes:[{citation:'S1',quote:'Only eligible members.'}]}]}}
}]};
const context=vm.createContext({$,ResearchView,URLSearchParams,location:{search:'',hash:''},AnswerFormat:{renderHTML:()=>'<p>Saved answer</p>'},
  esc:x=>String(x??''),sourceNotices:()=>'',sourceCard:s=>'<div id="citation-'+s.citation+'"></div>',
  api:async path=>path==='/api/conversations'?[thread]:thread,showError:e=>{throw Error(e);},
  renderSelection(){},updateAskButton(){},lastResult:null,lastResearchJob:null,selectedDocuments:[]});
vm.runInContext(fs.readFileSync(require.resolve('../web/conversations.js'),'utf8'),context);
(async()=>{
  assert.equal($('#conversation-continue').hidden,true);
  await $('#conversation-list').onchange({target:{value:'thread-a'}});
  const html=$('#conversation-history').innerHTML;
  assert.match(html,/Evidence limitations/);assert.match(html,/Only eligible members/);
  assert.match(html,/data-citation="S1"/);assert.match(html,/id="turn-one-S1"/);
  assert.equal($('#conversation-continue').hidden,false);
  $('#conversation-continue').onclick();assert($('#question').scrolled && $('#question').focused);
  vm.runInContext('Conversations.busy(true)',context);assert.equal($('#conversation-continue').disabled,true);
  vm.runInContext('Conversations.busy(false);Conversations.reset()',context);
  assert.equal($('#conversation-continue').hidden,true);assert.equal($('#conversation-history').innerHTML,'');
  console.log('Conversations: saved advisory findings, scoped citations, follow-up focus and reset passed.');
})().catch(e=>{console.error(e);process.exitCode=1;});
