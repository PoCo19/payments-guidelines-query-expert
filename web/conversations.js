"use strict";
const Conversations=(()=>{
  let current=null,running=false;
  const fieldMap={series:'series',cutoff:'cutoff',feature:'feature',entity:'entity',fiscal_year:'fiscal-year',mode:'mode',method:'method',scope:'scope',route:'route',answer_style:'answer-style'};
  async function list(){
    const rows=await api('/api/conversations');
    $('#conversation-list').innerHTML='<option value="">Choose a saved conversation</option>'+rows.map(r=>'<option value="'+esc(r.id)+'">'+esc(r.title)+'</option>').join('');
    $('#conversation-list').value=current?.id || '';
    if(typeof Desk!=='undefined')Desk.setConversations(rows,current?.id,running);
  }
  function render(skipLatest=false){
    const turns=current?.turns || [];
    if(typeof Desk!=='undefined')Desk.threadState(current,running);
    $('#conversation-title').textContent=current?.title || 'New conversation';
    $('#conversation-title').hidden=!current;
    $('#conversation-delete').disabled=running || !current;
    $('#conversation-export').hidden=!turns.length;
    $('#conversation-continue').hidden=!turns.length;
    $('#conversation-continue').disabled=running;
    $('#conversation-export').href=current?'/api/conversation/export?id='+encodeURIComponent(current.id):'#';
    $('#conversation-history').innerHTML=turns.slice(0,skipLatest?-1:undefined).map(t=>{
      const r=t.result || {},sources=r.sources || [];
      return '<article class="conversation-turn" id="turn-'+esc(t.id)+'" data-turn="'+esc(t.id)+'"><h3>'+esc(t.request.query)+'</h3><p class="micro">Turn '+t.ordinal+' · '+esc(t.status)+'</p>'+
        (t.resolved_query && t.resolved_query!==t.request.query?'<details><summary>Question used for retrieval</summary><p>'+esc(t.resolved_query)+'</p></details>':'')+
        (t.conversation_context?.history_truncated?'<p class="micro">Recent conversation context was shortened to fit the model. Name an earlier document or point explicitly if needed.</p>':'')+
        (t.error?'<p class="notice">'+esc(t.error)+'</p>':'<p class="micro">'+esc(ResearchView.answerNotice(r))+'</p>'+AnswerFormat.renderHTML(r))+
        ResearchView.details(sourceNotices(r.warnings || [],sources)+ResearchView.render(r.retrieval_trace || {},r.coverage_check))+'<details class="turn-sources"><summary>Saved source excerpts ('+sources.length+')</summary>'+sources.map(s=>sourceCard(s).replace('id="citation-'+esc(s.citation)+'"','id="turn-'+esc(t.id)+'-'+esc(s.citation)+'"')).join('')+'</details></article>';
    }).join('');
  }
  async function open(id){
    current=await api('/api/conversation?id='+encodeURIComponent(id));
    $('#results').innerHTML='';lastResult=null;lastResearchJob=null;$('#question').value='';
    $('#current-question').textContent='';$('#resolved-question').textContent='';
    const last=current.turns.at(-1)?.request;
    if(last){
      for(const [key,id] of Object.entries(fieldMap))if(last[key]!==undefined)$('#'+id).value=last[key];
      $('#rerank').value=String(last.rerank!==false);
      selectedDocuments=[];
      for(const id of last.document_ids || []){
        try{selectedDocuments.push((await api('/api/document?id='+encodeURIComponent(id))).document);}
        catch{showError('A previously selected document is no longer available. Select the intended scope again.');}
      }
      renderSelection();updateAskButton();
    }
    render();await list();$('#empty-state').hidden=!!current.turns.length;
    if(typeof Desk!=='undefined')Desk.sources(current.turns.at(-1)?.result);
  }
  async function before(request){
    if(!current)current=await api('/api/conversation/create',{});
    render();
    return {...request,conversation_id:current.id,conversation_revision:current.revision};
  }
  async function completed(result){
    if(!result.conversation)return;
    current=await api('/api/conversation?id='+encodeURIComponent(result.conversation.id));render(true);await list();
    const t=current.turns.at(-1);
    $('#current-question').textContent=t.request.query;
    $('#resolved-question').textContent=(t.resolved_query && t.resolved_query!==t.request.query?'Searching for: '+t.resolved_query.split('\n')[0]:'')+(t.conversation_context?.history_truncated?' Recent conversation context was shortened to fit the model.':'');
  }
  function reset(){current=null;if(typeof Desk!=='undefined')Desk.sources(null);render();$('#conversation-list').value='';$('#results').innerHTML='';$('#current-question').textContent='';$('#resolved-question').textContent='';$('#question').value='';selectedDocuments=[];renderSelection();lastResult=null;lastResearchJob=null;$('#empty-state').hidden=false;}
  $('#conversation-new').onclick=()=>{if(!$('#search-button').disabled)reset();};
  $('#conversation-continue').onclick=()=>{if(!running){$('#question').scrollIntoView({block:'center'});$('#question').focus({preventScroll:true});}};
  $('#conversation-list').onchange=async e=>{if(!e.target.value)return;try{await open(e.target.value);}catch(e){showError(e.message);}};
  $('#conversation-delete').onclick=async()=>{if(!current || !confirm('Delete this conversation and its saved turns?'))return;try{await api('/api/conversation/delete',{id:current.id});reset();await list();}catch(e){showError(e.message);}};
  $('#conversation-history').addEventListener('click',event=>{
    const button=event.target.closest('[data-citation]');if(!button)return;
    const turn=button.closest('[data-turn]');if(!turn)return;
    event.stopPropagation();
    if(typeof Desk!=='undefined'){const t=current?.turns.find(t=>t.id===turn.dataset.turn);if(Desk.citation(button.dataset.citation,t?.result?.sources))return;}
    turn.querySelector('.turn-sources').open=true;
    document.getElementById('turn-'+turn.dataset.turn+'-'+button.dataset.citation)?.scrollIntoView({block:'center'});
  });
  list().catch(e=>showError(e.message));render();
  const linkedConversation=new URLSearchParams(location.search).get('conversation');
  if(linkedConversation)open(linkedConversation).then(()=>{
    document.getElementById(location.hash.slice(1))?.scrollIntoView({block:'start'});
  }).catch(e=>showError(e.message));
  return {before,completed,reset,active:()=>!!current,busy(value){running=value;if(typeof Desk!=='undefined')Desk.threadState(current,value);for(const id of ['conversation-new','conversation-list','conversation-delete','conversation-continue'])$('#'+id).disabled=value || (id==='conversation-delete' && !current);},async failed(){if(current)await open(current.id);}};
})();
