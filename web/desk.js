/* Presentation-only workspace controls. Retrieval and stored results remain unchanged. */
"use strict";
const Desk = (() => {
  const q = id => document.getElementById(id);
  const safe = value => String(value ?? '').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
  let activeSources = [], conversationRows = [], selectedThread = '', isBusy = false, libraryToken = 0;
  function setView(view) {
    document.body.dataset.deskView=view;
    if(q('desk-conversations')) q('desk-conversations').hidden=view!=='explore';
    document.body.classList.remove('nav-open');
    q('desk-menu')?.setAttribute('aria-expanded','false');
  }
  function setConversations(rows,id,busy=false) {
    conversationRows=rows;selectedThread=id || '';isBusy=busy;
    const target=q('desk-thread-list'); if(!target)return;
    target.innerHTML=rows.length?rows.map(r=>'<button class="thread-link'+(r.id===selectedThread?' selected':'')+'" data-thread="'+safe(r.id)+'" '+(busy?'disabled':'')+' '+(r.id===selectedThread?'aria-current="true"':'')+' title="'+safe(r.title)+'">'+safe(r.title)+'</button>').join(''):'<p class="micro">Your conversations will appear here.</p>';
    if(q('desk-new-thread'))q('desk-new-thread').disabled=busy;
  }
  function threadState(current,busy=false) {
    document.body.classList.toggle('has-conversation',!!current?.turns?.length);
    q('question')?.setAttribute('placeholder',current?.turns?.length?'Ask a follow-up in this conversation…':'e.g. What does OC 186A say about UPI Tap & Pay?');
    setConversations(conversationRows,current?.id,busy);
  }
  function sources(result) {
    activeSources=result?.sources || [];
    const panel=q('desk-evidence');if(!panel)return;
    panel.hidden=!activeSources.length;
    if(activeSources.length) showSource(activeSources[0]);
    else panel.innerHTML='';
  }
  function showSource(source) {
    const panel=q('desk-evidence');if(!panel || !source)return;
    panel.hidden=false;
    panel.innerHTML='<div class="desk-panel-title"><h2>Source evidence</h2><button type="button" id="desk-close-evidence" aria-label="Close evidence panel">Close</button></div><label class="desk-source-select">Passage<select id="desk-source-choice">'+activeSources.map((s,i)=>'<option value="'+i+'" '+(s===source?'selected':'')+'>'+safe(s.citation+' · '+(s.reference_label || s.title))+'</option>').join('')+'</select></label>'+sourceCard(source).replace(/id="citation-[^"]*"/,'') ;
    q('desk-close-evidence').onclick=()=>{panel.hidden=true;};
    q('desk-source-choice').onchange=e=>showSource(activeSources[Number(e.target.value)]);
  }
  function citation(id,turnSources) {
    if(turnSources)activeSources=turnSources;
    const source=activeSources.find(s=>s.citation===id);
    if(!source)return false;
    showSource(source);
    if(matchMedia('(max-width: 1100px)').matches)q('desk-evidence').scrollIntoView({block:'start',behavior:'smooth'});
    q('desk-source-choice')?.focus({preventScroll:true});
    return true;
  }
  async function previewDocument(id) {
    const token=++libraryToken, panel=q('desk-library-preview');if(!panel)return;
    panel.hidden=false;panel.innerHTML='<p role="status">Loading document details…</p>';
    if(matchMedia('(max-width: 1100px)').matches)panel.scrollIntoView({block:'start',behavior:'smooth'});
    document.querySelectorAll('[data-library-preview]').forEach(b=>b.closest('.library-row').classList.toggle('selected',b.dataset.libraryPreview===id));
    try {
      const data=await api('/api/document?id='+encodeURIComponent(id));if(token!==libraryToken)return;
      const d=data.document;
      panel.innerHTML='<div class="desk-panel-title"><h2>Document preview</h2><button type="button" id="desk-close-preview">Close</button></div><span class="tag">'+safe(d.series)+'</span><h3>'+safe(refLabel(d))+'</h3><p class="preview-subject">'+safe(d.subject)+'</p><dl class="desk-metadata"><dt>Issued</dt><dd>'+safe(d.issue_date || 'Date unknown')+'</dd><dt>Text</dt><dd>'+safe(availabilityName(d.availability))+'</dd></dl>'+(d.withdrawal?'<p class="notice error">Withdrawn. Retained for inspection; excluded from new answers.</p>':'')+'<div class="preview-actions"><button class="primary" data-document="'+safe(d.id)+'">Open document</button>'+(d.source_pdf?'<a target="_blank" rel="noopener" href="'+safe(sourceURL(d.source_pdf))+'">View original</a>':'')+'</div>'+(d.availability==='converted'&&!d.withdrawal?'<div class="preview-actions secondary-actions"><button data-select-circular="'+safe(d.id)+'" data-selection-mode="summary">Summarise</button><button data-select-circular="'+safe(d.id)+'" data-selection-mode="compare">Add to comparison</button></div>':'<p class="micro">Requirements cannot be inferred from unavailable text.</p>');
      q('desk-close-preview').onclick=()=>{++libraryToken;panel.hidden=true;};
    }catch(e){if(token===libraryToken)panel.innerHTML='<p class="notice error">'+safe(e.message)+'</p>';}
  }
  function clearPreview(){++libraryToken;if(q('desk-library-preview'))q('desk-library-preview').hidden=true;}
  function organiseSources(result){
    // Keep evidence-only and outage results open; collapse duplicates of the side panel only for an answer.
    if(result.mode!=='generate' || !result.claims?.length)return;
    const grid=document.querySelector('#results .source-grid');if(!grid)return;
    const detail=document.createElement('details'),summary=document.createElement('summary');
    detail.className='desk-all-sources';summary.textContent='All source excerpts ('+(result.sources || []).length+')';
    grid.before(detail);detail.append(summary,grid);
  }
  function init() {
    q('desk-menu')?.addEventListener('click',()=>{const open=document.body.classList.toggle('nav-open');q('desk-menu').setAttribute('aria-expanded',String(open));});
    document.addEventListener('keydown',e=>{if(e.key==='Escape'){document.body.classList.remove('nav-open');q('desk-menu')?.setAttribute('aria-expanded','false');}});
    q('desk-new-thread')?.addEventListener('click',()=>{if(!isBusy){Conversations.reset();setView('explore');q('question').focus();}});
    q('desk-thread-list')?.addEventListener('click',e=>{const b=e.target.closest('[data-thread]');if(!b||isBusy)return;setView('explore');q('conversation-list').value=b.dataset.thread;q('conversation-list').dispatchEvent(new Event('change',{bubbles:true}));});
    document.addEventListener('click',e=>{const b=e.target.closest('[data-library-preview]');if(b)previewDocument(b.dataset.libraryPreview);});
    for(const button of document.querySelectorAll('[data-monitor-section]'))button.addEventListener('click',()=>{q('monitor-section').value=button.dataset.monitorSection;q('monitor-section').dispatchEvent(new Event('input',{bubbles:true}));});
    const syncSections=()=>document.querySelectorAll('[data-monitor-section]').forEach(b=>{const on=b.dataset.monitorSection===q('monitor-section').value;b.classList.toggle('selected',on);b.setAttribute('aria-pressed',String(on));});
    q('monitor-section')?.addEventListener('input',syncSections);if(q('monitor-section'))syncSections();
  }
  if(typeof document!=='undefined')document.addEventListener('DOMContentLoaded',init);
  return {setView,setConversations,threadState,sources,citation,previewDocument,clearPreview,organiseSources,safe};
})();
if(typeof module!=='undefined')module.exports={safe:Desk.safe};
