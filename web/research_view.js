(function(root) {
  'use strict';
  const esc = value => String(value ?? '').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
  const cite = value => '<button class="citation-button" data-citation="'+esc(value)+'">'+esc(value)+'</button>';
  function warningText(warning, sources=[]) {
    let text=String(warning);
    // Match only the leading source identifier, never rewrite source quotations.
    const source=sources.find(s=>s.document_id && text.startsWith(s.document_id+':'));
    if(source?.title) text=source.title+text.slice(source.document_id.length);
    return text.replace('Some evidence was omitted by the passage/character budget. Coverage is partial.',
      'Not all retrieved evidence fit in this answer. Coverage is partial.')
      .replace('Research entity was not specified. Source-specific applicability must remain explicit in the answer.',
      'No participant role was selected. Check which requirements apply to your organisation.')
      .replace('additional completeness review','automated completeness check')
      .replace('Inspect the evidence review below.','Open Evidence limitations to inspect the flagged points.');
  }
  function answerNotice(result) {
    if (result.response_status === 'incomplete' && result.claims?.length)
      return 'This answer may be incomplete.';
    if (result.response_status === 'draft' && result.claims?.length)
      return '';
    return result.answer || '';
  }
  function notices(warnings=[], sources=[]) {
    if (!warnings.length) return '';
    return '<details class="evidence-notes"><summary>Evidence details · '+warnings.length+' notes</summary><ul>'+[...new Set(warnings)].map(w=>'<li>'+esc(warningText(w,sources))+'</li>').join('')+'</ul></details>';
  }
  function details(content) {
    return content ? '<details class="answer-details"><summary>Answer details</summary>'+content+'</details>' : '';
  }
  function groupDetails(container) {
    const nodes=Array.from(container.children).filter(n=>n.matches('details.trace-box, details.evidence-notes, details.notice'));
    if(!nodes.length)return;
    const wrapper=document.createElement('details'),summary=document.createElement('summary');
    wrapper.className='answer-details';summary.textContent='Answer details';
    nodes[0].before(wrapper);wrapper.append(summary,...nodes);
  }
  function sourceDetails(doc, pages=[]) {
    return '<details class="source-details"><summary>Source details</summary>'+
      (doc.metadata_quality?'<p>'+esc(doc.metadata_quality.replaceAll('_',' '))+'</p>':'')+
      (doc.notes || doc.source_notes || []).map(note=>'<p>'+esc(note)+'</p>').join('')+
      '<ul>'+pages.map(p=>'<li>Page '+esc(p.source_page)+' · '+esc((p.method || 'Extraction method not recorded').replaceAll('_',' '))+' · '+esc((p.review_status || 'Not independently reviewed').replaceAll('_',' '))+(p.needs_priority_review?' · Priority review':'')+'</li>').join('')+'</ul></details>';
  }
  function checkLabel(status) {
    return {
      issues_flagged:'Possible evidence gaps or conflicting qualifications found.',
      no_additional_issue_flagged:'No additional issue flagged in the supplied evidence. This does not establish completeness.',
      unavailable:'Completeness check unavailable; omissions have not been checked.',
      invalid_output:'Completeness check returned invalid output; no conclusion is available.',
      disabled:'Completeness check disabled.',
      not_needed_for_simple_scope:'Additional cross-document check not needed for this scope.',
      not_run:'Completeness check not run.'
    }[status] || (status ? 'Completeness check status unknown; inspect diagnostics.' : 'No completeness check is recorded.');
  }
  function progressLabel(stage) {
    return {'Preparing cited draft':'Preparing answer', 'Reviewing scope and omissions':'Checking evidence coverage'}[stage] || stage;
  }
  function render(trace, review) {
    if (!trace.query_plan) return '';
    const plan = trace.query_plan;
    const coverage = trace.aspect_coverage || [];
    let html = '<details class="trace-box evidence-coverage"><summary>Scope and evidence coverage</summary><p>Researching for: '+esc(plan.entity || 'No specific entity selected')+'. '+esc(plan.product_filter ? 'Product filter: '+plan.product_filter+'.' : 'Searching across available products and sources.')+'</p>';
    html += '<div class="evidence-table-wrap"><table><thead><tr><th>Question aspect</th><th>Evidence located</th></tr></thead><tbody>'+coverage.map(a=>'<tr><td>'+esc(a.label)+'</td><td>'+(a.citations.length ? a.citations.map(cite).join(' ') : 'Not located — answer may be partial')+'</td></tr>').join('')+'</tbody></table></div>';
    html += '<p class="micro">These are passage-matching hints, not a completeness score or a decision about legal applicability.</p>';
    const documents = new Map();
    for (const s of trace.evidence_map || []) {
      const key = s.document_id || s.title;
      if (!documents.has(key)) documents.set(key,{...s,citations:[]});
      documents.get(key).citations.push(s.citation);
    }
    html += '<ul>'+Array.from(documents.values()).map(s=>'<li>'+esc(s.title)+' · '+esc(s.source_group)+(s.document_type && s.document_type!=='Unrecorded' ? ' · '+esc(s.document_type) : '')+'<br>'+s.citations.map(cite).join(' ')+'</li>').join('')+'</ul></details>';
    if (review?.status === 'issues_flagged') {
      html += '<details class="evidence-notes"><summary>Evidence limitations · '+(review.findings || []).length+' flagged points</summary><p>Automated checks flagged these possible gaps or conflicting qualifications. Verify them against the cited sources.</p>'+(review.findings || []).map(f=>'<p><b>'+esc(f.kind.replaceAll('_',' '))+':</b> '+esc(f.reason)+'</p>'+f.quotes.map(q=>'<blockquote>'+cite(q.citation)+' '+esc(q.quote)+'</blockquote>').join('')).join('')+'</details>';
    } else if (review) {
      const unavailable=['unavailable','invalid_output','not_run','disabled'].includes(review.status);
      html += '<details class="evidence-notes"><summary>'+(unavailable?'Evidence check · '+esc(review.status.replaceAll('_',' ')):'Evidence check details')+'</summary><p>'+esc(checkLabel(review.status))+'</p>';
      if (review.failure_reason) html += '<p><b>Why the check could not complete</b></p><p>'+esc(review.failure_reason)+'</p>';
      html += '</details>';
    }
    return html;
  }
  function markdown(trace, review) {
    if (!trace.query_plan) return '';
    let text = '\n## Scope and evidence coverage\n\nResearching for: '+(trace.query_plan.entity || 'Unspecified')+'\n\n';
    for (const a of trace.aspect_coverage || []) text += '- '+a.label+': '+(a.citations.join(', ') || 'Not located')+'\n';
    text += '\nHeuristic passage coverage, not proof of completeness or applicability.\n';
    for (const s of trace.evidence_map || []) text += '\n'+s.citation+': '+s.title+' | '+s.source_group+' | '+s.document_type+' | page '+s.page+'\n';
    if (review) {
      text += '\nAutomated completeness check: '+review.status+'\n';
      if (review.failure_reason) text += '\nCheck failure: '+review.failure_reason+'\n';
      for (const f of review.findings || []) text += '\nPOSSIBLE ISSUE ('+f.kind+'): '+f.reason+'\n'+f.quotes.map(q=>q.citation+': '+q.quote).join('\n')+'\n';
    }
    return text;
  }
  const api = {render, markdown, answerNotice, checkLabel, progressLabel, warningText, notices, details, groupDetails, sourceDetails};
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  else root.ResearchView = api;
})(typeof globalThis !== 'undefined' ? globalThis : this);
