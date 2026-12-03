"use strict";
const SourceMonitor=(()=>{
  let busy=false,documents=[],scheduleDirty=false,productLabels={},checkPending=false;
  const when=value=>value?new Date(value).toLocaleString():'Never';
  const sectionName={circulars:'Circulars',consolidated:'Consolidated',cancelled:'Cancelled / withdrawn',unclassified:'Section unverified'};
  function analysisHTML(a,key){
    if(!a)return '';
    const label=({pending:'Queued for local AI analysis',completed:'AI briefing available',partial:'Partial AI briefing',needs_source_review:'Source review needed',unavailable:'AI analysis unavailable',stale:'Previous briefing is out of date'})[a.status] || 'AI analysis';
    if(a.status==='stale')return '<p class="notice">'+esc(label)+'. Analyse again before use.</p>';
    return '<details data-monitor-briefing="'+esc(key)+'"><summary>'+esc(label)+'</summary><p>'+esc(a.note || a.error || 'Analysis runs when the local worker is available, or use Analyse document.')+'</p>'+(a.partial_text?'<p class="notice">Only part of the document was analysed. Review the original for complete requirements.</p>':'')+(a.findings || []).map(f=>'<p>'+esc(f.statement)+'</p><blockquote>'+esc(f.quote)+'</blockquote><p class="micro">Extracted source page '+esc(f.page)+'</p>').join('')+'</details>';
  }
  const libraryLabel={indexed:'In library · saved snapshot',not_indexed:'Not yet in library',needs_review:'Extraction review needed',withdrawn:'Withdrawn',unavailable:'No public PDF',section_unverified:'Section check needed'};
  function renderDocuments(){
    const opened=new Set([...($('#monitor-documents').querySelectorAll?.('details[open]') || [])].map(d=>d.dataset.monitorBriefing));
    const query=$('#monitor-query').value.toLowerCase(),product=$('#monitor-product').value,event=$('#monitor-event').value,section=$('#monitor-section').value,library=$('#monitor-library').value;
    const filtered=documents.filter(d=>(!library || d.library_status===library) && (!product || d.product===product) && (!event || d.event===event) && (!section || (d.section || 'unclassified')===section) && (!query || d.title.toLowerCase().includes(query)));
    $('#monitor-count').textContent=filtered.length+' matching listings; showing up to 50. Narrow by product or title.';
    $('#monitor-documents').innerHTML=filtered.length?filtered.slice(0,50).map(d=>{
      const kind=d.section || 'unclassified',canUse=['circulars','consolidated'].includes(kind) && d.availability==='public_pdf';
      const notice=kind==='cancelled'?'Withdrawn by NPCI: excluded from intake and matched library documents are excluded from new answers.':kind==='unclassified'?'Run a successful section-aware check before intake.':kind==='consolidated'?'Dated compilation; check later amendments.':d.availability==='unavailable'?'Public document unavailable; contents have not been analysed.':d.availability==='attachment'?'Attachment listed; manual extraction required.':'';
      return '<article class="intake-item"><span class="tag">'+esc(libraryLabel[d.library_status] || 'Library status unchecked')+'</span> <span class="tag">'+esc(productLabels[d.product] || d.product)+' · '+esc(({baseline:'Existing at first check',new_listing:'New listing',changed_listing:'Updated listing',section_classified:'Section verified'})[d.event] || d.event.replaceAll('_',' '))+'</span> <span class="tag">'+esc(sectionName[kind])+'</span><h3>'+esc(d.title)+'</h3><p class="micro">Last verified: '+esc(when(d.last_seen))+' · Listed year: '+esc(d.year || 'Not recorded')+'</p><p>'+esc(notice)+'</p><a target="_blank" rel="noopener" href="'+esc(sourceURL(d.listing_url))+'">Official listing ↗</a> '+(canUse && d.library_status!=='indexed'?'<button data-monitor-download="'+esc(d.key)+'">Add to library</button> <button data-monitor-analyse="'+esc(d.key)+'">Analyse document</button>':'')+analysisHTML(d.analysis,d.key)+'</article>';
    }).join(''):documents.length?'<p>No listings match these filters. Try another title or product.</p>':'<p>No verified listing records yet. A failed check does not establish that there are no new circulars.</p>';
    for(const detail of ($('#monitor-documents').querySelectorAll?.('details[data-monitor-briefing]') || []))detail.open=opened.has(detail.dataset.monitorBriefing);
  }
  async function refresh(){
    try{
      const s=await api('/api/monitor');
      if(!scheduleDirty){$('#monitor-enabled').checked=!!s.settings.enabled;$('#monitor-interval').value=s.settings.interval_hours;}
      $('#monitor-note').textContent=s.schedule_note;
      $('#monitor-lifecycle').textContent=(s.excluded_library_documents ?? 0)+' library records excluded as withdrawn. Original copies retained.';
      const unresolved=s.withdrawal_identity_review || [];
      $('#monitor-identity-review').hidden=!unresolved.length;
      $('#monitor-identity-review').innerHTML='<summary>Matching audit: '+unresolved.length+' candidate pairs across '+new Set(unresolved.map(r=>r.document_id)).size+' older records</summary><p>This preliminary audit compares shared circular numbers. It includes unrelated circulars that reuse a number in different years, as well as changed or truncated titles. These are not confirmed withdrawals or necessarily conflicting documents; they remain searchable. The withdrawal cleanup is not yet fully reconciled.</p>'+unresolved.map(r=>'<article class="intake-item"><b>'+esc(r.old_title)+'</b><p>Older year: '+esc(r.old_year || 'Not recorded')+' · Withdrawn listing year: '+esc(r.withdrawn_year || 'Not recorded')+'</p><p>'+esc(r.withdrawn_title)+'</p><a target="_blank" rel="noopener" href="'+esc(sourceURL('https://www.npci.org.in/circulars/'+r.withdrawn_key.split(':')[0]))+'">Compare official listing ↗</a></article>').join('');
      productLabels=Object.fromEntries(s.sources.map(x=>[x.product,x.label]));
      const failedSources=s.sources.filter(x=>x.error);
      const blockedSources=failedSources.filter(x=>/HTTP 403/.test(x.error));
      const running=s.last_run?.status==='running';
      $('#monitor-check').disabled=checkPending || running;
      $('#monitor-check').textContent=checkPending || running?'Checking…':'Check now';
      $('#monitor-failure').hidden=!failedSources.length && s.last_run?.status!=='failed';
      $('#monitor-failure').textContent=(blockedSources.length?'NPCI denied automated access (HTTP 403). ':'')+'Freshness is unverified for '+failedSources.length+' product page(s). Saved listings retained; see page status below.';
      $('#monitor-manual').hidden=!failedSources.length;
      const runLabel=({failed:'Could not verify listings',partial:'Some listings could not be verified',completed:'Completed',running:'Checking official listings',interrupted:'Interrupted — retry required'})[s.last_run?.status] || 'Not checked';
      $('#monitor-state').textContent='Last run: '+runLabel+(s.last_run?.finished?' · '+when(s.last_run.finished):'')+'. Next scheduled check: '+(s.next_check_epoch?when(s.next_check_epoch*1000):'Paused');
      $('#monitor-sources').innerHTML=s.sources.map(x=>'<article class="intake-item"><b>'+esc(x.label)+'</b> · <a target="_blank" rel="noopener" href="'+esc(x.url)+'">Official listing ↗</a><p>Last attempt: '+esc(when(x.last_attempt))+' · Last successful check: '+esc(when(x.last_success))+'</p>'+(x.section_coverage?'<p>Sections checked: '+x.section_coverage.sections.map(c=>esc(c.label)+' ('+esc(c.count)+')').join(' · ')+'</p><p class="micro">Other sections outside this monitor: '+esc(x.section_coverage.ignored_sections.join(', ') || 'None')+'</p>':'<p>Section coverage not yet verified.</p>')+(x.error?'<p class="notice error">'+esc(x.error)+'</p>':'')+'</article>').join('');
      documents=s.documents;renderDocuments();
    }catch(e){$('#monitor-state').textContent='Status unavailable. Check that the local app is running; displayed records may be out of date.';showError(e.message);}
  }
  for(const id of ['monitor-query','monitor-product','monitor-event','monitor-section','monitor-library'])$('#'+id).addEventListener('input',renderDocuments);
  for(const id of ['monitor-enabled','monitor-interval'])$('#'+id).addEventListener('input',()=>{scheduleDirty=true;});
  $('#monitor-check').onclick=async()=>{
    if(checkPending || $('#monitor-check').disabled)return;
    checkPending=true;$('#monitor-check').disabled=true;$('#monitor-check').textContent='Checking…';
    try{await api('/api/monitor/check',{});$('#monitor-state').textContent='Checking official listings…';}
    catch(e){showError(e.message);}
    finally{checkPending=false;$('#monitor-check').disabled=false;$('#monitor-check').textContent='Check now';await refresh();}
  };
  $('#monitor-refresh').onclick=refresh;
  $('#monitor-settings').onsubmit=async e=>{e.preventDefault();try{await api('/api/monitor/settings',{enabled:$('#monitor-enabled').checked,interval_hours:Number($('#monitor-interval').value)});scheduleDirty=false;await refresh();}catch(e){showError(e.message);}};
  $('#monitor-documents').onclick=async e=>{
    const b=e.target.closest('[data-monitor-download], [data-monitor-analyse]');if(!b || busy)return;busy=true;b.disabled=true;
    try{if(b.dataset.monitorAnalyse){await LocalJob.run('/api/monitor/analyse',{key:b.dataset.monitorAnalyse},message=>{$('#monitor-state').textContent=message;});await refresh();return;}const preview=await LocalJob.run('/api/monitor/download',{key:b.dataset.monitorDownload},message=>{$('#monitor-state').textContent=message;});Intake.addPreview(preview);setView('intake');$('#intake-uploads').scrollIntoView({block:'start'});}
    catch(e){showError(e.message);}finally{busy=false;b.disabled=false;}
  };
  setInterval(()=>{if(!$('#monitor').hidden)refresh();},10000);
  return {refresh};
})();
