"""Build the final report and shared slide content from saved evaluation metrics.

Authoring dependency: reportlab (not required by the application).
Run after tools/summarize_final_evaluation.py. Never invent missing results.
"""
import json
import shutil
from pathlib import Path
from xml.sax.saxutils import escape
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet,ParagraphStyle
from reportlab.lib.enums import TA_LEFT
from reportlab.platypus import SimpleDocTemplate,Paragraph,Spacer,Table,TableStyle,PageBreak,KeepTogether
from reportlab.lib.pagesizes import A4

ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'output/final'
TITLE='Payments Guidelines Query Expert'
MEMBERS=['Aryan Sinha','Umang Singh Chauhan','Varghese C','Preetha S Nair','Neha Pandey']
GREEN='#235443';INK='#172923';MUTED='#53635D'


def main():
    OUT.mkdir(parents=True,exist_ok=True)
    m=json.loads((ROOT/'evaluation/final_20261203/metrics.json').read_text(encoding='utf-8'))
    a=m['answers'];g=m['graph'];r=m['ragas'];w=m['workflow']
    qa=ROOT/'tmp/presentation-audit-20261203';assets=OUT/'assets';assets.mkdir(exist_ok=True)
    for src,dest in [('05-live-answer-after.jpg','answer-and-source.jpg'),('06-monitor-after.jpg','source-updates.jpg')]:
        # Reviewed screenshots are versioned with the deliverable so colleagues
        # can rebuild without the original author's temporary browser folder.
        if not (assets/dest).exists():
            shutil.copy2(qa/src,assets/dest)
    table_retrieval=[['Method','Evidence found','Empty negatives','Median ms']]+[
        [name.replace('_reranked',' + reranker'),f"{v['anchors_found']}/{v['anchors_expected']}",f"{v['negative_empty']}/{v['negative_cases']}",str(v['median_ms'])] for name,v in m['retrieval'].items()]
    graph_line=f"Graph on: {g['graph']['anchors_found']}/{g['graph']['anchors_expected']} anchors. Graph off: {g['baseline']['anchors_found']}/{g['baseline']['anchors_expected']}."
    ragas_rows=[['Metric','Mean','Scored cases']]+[[n.replace('_',' ').capitalize(),f"{v['mean']:.3f}",str(v['scored'])] for n,v in r.items()]
    # Shared content feeds the report, editable deck and speaker notes.
    slides=[
      dict(title=TITLE,subtitle='Answers to payment questions, with sources you can inspect',kind='cover',
           body=['Final capstone submission','T27','Application: Payments Research Desk','NPCI circulars'],
           notes='Our project addresses a payments research task. A question can depend on an introductory circular, a later amendment and a condition elsewhere. We built a local assistant that retrieves those sources and explains them with citations. The application is called Payments Research Desk. This presentation describes what works today, what the current evaluations establish and the limitations that still require independent review.'),
      dict(title='The problem is interpreting scattered requirements',subtitle='For product, operations and compliance teams in banks and fintechs',kind='columns',
           sections=[['Research challenge','A relevant document may omit the condition needed to answer the question.\n\nSimilar terminology and revised provisions make attribution difficult.'],['Our scope','Research NPCI circulars, inspect cited evidence and compare documents.\n\nCompliance decisions and automatic implementation actions remain outside scope.']],
           notes='The user needs more than a matching sentence. They need the conditions that restrict a requirement and the source that introduced or amended it. A plausible answer with an incorrect date or scope can be misleading. We keep the implemented corpus NPCI-only so that the team can demonstrate a manageable end-to-end product. Reduced research effort is our intended benefit. We have not yet measured time saved against a manual task baseline.'),
      dict(title='Two workflows share the same evidence engine',subtitle='Saved work supports both workflows without making approval mandatory',kind='columns',
           sections=[['Ask a question','Ask a question and continue with grounded follow-ups.\n\nRead citations, inspect the original and save or export the result.'],['Understand a change','Select a document and comparison sources.\n\nReview a cited change summary and unresolved questions. Proposed actions remain separate from documented requirements.']],
           notes='Ask a question is the everyday research flow. A conversation keeps the user’s follow-ups together. Understand a change starts with selected documents and provides a comparison. Saving and optional human sign-off concern an individual work item. They are separate from the benchmark used to evaluate the product. Neither approving an answer nor editing saved work retrains the model. The older cross-functional orchestration experiment is outside this submission.'),
      dict(title='Fresh evidence enters every generated answer',subtitle='Pretrained local models with bounded retrieval and support checks',kind='flow',
           flows=[['Prepare','Source review','Owned chunks','BM25 / Chroma','SQLite / graph'],['Answer','Question / scope','Retrieve / rank','Bounded evidence','Generate / check']],
           body=['Follow-ups use recent turns from the current conversation to resolve intent.','The answer uses newly retrieved source passages. Earlier AI answers are not source evidence.'],
           notes='The upper path prepares the library. The lower path runs for each answer. BM25 handles exact terminology, embeddings handle semantic similarity and the local reranker orders eligible candidates on applicable routes. Summary and comparison routes prioritize document coverage. The model proposes cited statements, then the support path validates them and may attempt bounded repair. We use pretrained models because the knowledge changes and must retain attribution; fine-tuning is not required to update documents.'),
      dict(title='Chunks retain circular and page ownership',subtitle='Final source package includes OC242 and preserves unavailable inventory records',kind='data',
           values=[['Inventory records','1,922'],['Converted documents','1,563'],['Source pages','4,848'],['Chunks','14,167']],
           body=['Split by recognised page, heading and clause boundaries.','Long blocks: at most 220 words, with 35-word overlap.','Retain document ID, page, headings and neighbouring passage links.','Converted totals precede runtime withdrawal exclusions.'],
           notes='The register contains records even when text is unavailable. Converted does not mean every document is currently eligible: verified withdrawals are excluded during retrieval. Chunks never mix different circulars or pages. Markdown can still contain OCR errors, so source corrections require checking the original and rebuilding affected chunks. OC242 is a 22-page scanned source added through the versioned intake pipeline. Its transcription has an AI visual-review trail; independent source review remains pending.'),
      dict(title='Graph assistance recovers selected related evidence',subtitle='Maintained coverage: 55 anchors and 13 relationships across six UPI topic groups',kind='columns',
           sections=[['What it adds','Source-backed links connect an introduction, amendment and relevant qualification.\n\nTraversal remains bounded and respects selected scope.'],['What it does not infer','A shared number, suffix or topic does not prove supersession.\n\nWhole-corpus automatic expansion remains excluded. All other eligible documents remain searchable.']],
           notes='Graph assistance is part of the supported retrieval flow, with defined coverage. It uses source anchors rather than asking a model to invent unrestricted relationships. We retained it because selected development comparisons recovered missing evidence. We did not activate automatic whole-corpus expansion because a larger experiment showed no net retrieval gain. The relationships remain AI-assisted proposals awaiting independent review. This is a measured engineering choice, not a claim that graph retrieval universally improves every answer.'),
      dict(title='Source monitoring feeds a controlled intake process',subtitle='Twelve official NPCI product pages, including published consolidated and cancelled sections',kind='flow',
           flows=[['Discover','Scheduled check','New listing','Download / review','Build / activate']],
           body=['Latest full check: 12/12 products, 2,344 listings. Earlier same-day run: 4/12.','Failed checks retain the last successful snapshot. Scheduling requires a running server.','Discovery does not automatically index a document or establish that all rules are current.'],
           notes='Playwright reads the public product pages and their published sections, including pagination. The monitor tracks new and changed listing metadata. Qwen can provide an advisory briefing, but it does not approve a withdrawal or activate a new source. Withdrawals use exact identity checks and do not remove a whole amendment family. Access is intermittent, as the two preserved runs show. The current monitor cannot detect a PDF silently replaced behind an unchanged URL and listing metadata.'),
      dict(title='A question leads to an inspectable source',subtitle='Real current-version result: “What is the purpose of UPI OC 242?”',kind='screenshot',image='assets/answer-and-source.jpg',
           body=['UPI filter selected. Answer completed in 38.1 seconds. S10 opens the cited OC242 passage.'],
           notes='This is a genuine browser result, not a mocked answer. The user can read the response, click a citation and inspect the passage beside it. The final UI keeps detailed diagnostics collapsed while retaining actual incomplete or unavailable states. During verification this question exposed a reference-label mismatch between OC 242 and 242. We fixed whole-reference normalization and added tests for suffix identity, ambiguity and filters. No source text or embeddings changed for that lookup fix. This one example is not an accuracy result.'),
      dict(title='Retrieval coverage ties on the original 50 questions',subtitle='Fresh run on the final source snapshot, 3 December 2026',kind='table',table=table_retrieval,
           body=['50 questions = 44 positives + 6 negatives. Positive cases contain 55 expected source anchors.',graph_line+' Separate 40-case graph development comparison.'],
           notes='The four retrieval methods use identical questions and the same corpus. All find the expected passages on this relatively explicit-reference-heavy set. Reranking increases retrieval time without improving measured anchor coverage here. Summary and comparison routes bypass it, so this table is not a pure ranking test for every case. The graph comparison uses a separate development set with graph on and off. Both evaluations measure passage recovery, not whether the final answer is correct or complete.'),
      dict(title='Answer evaluation shows support and remaining gaps',subtitle='Twelve captured answers; the same local model generates and judges',kind='table',table=ragas_rows,
           body=[f"Negative abstention: {a['negative_abstained']}/{a['negative_cases']}. Citation IDs: {a['invalid_citations']} invalid across {a['claims']} retained claims.",f"Ten substantive requests: median {a['median_positive_seconds']:.2f}s, observed p95 {a['p95_positive_seconds']:.2f}s."],
           notes='These are provisional metric means, not an overall accuracy percentage. Ten cases have substantive answers. Eight have suitable draft references; summary, comparison and negatives explain different denominators. The same Qwen model generates and judges, which can share mistakes. RAG-030 remained incomplete and the RAG-039 completeness review was unavailable. Additional workflow checks passed four of five predefined negative controls. The instruction override was rejected, but a cited rebuttal violated the expected no-claims response. An isolated vague follow-up also answered too broadly. These are retained limitations, not acceptance passes. Independent source and answer review is still required.'),
      dict(title='Guardrails preserve scope and source attribution',subtitle='Presentation cleanup keeps the checks active and makes diagnostics easier to inspect',kind='columns',
           sections=[['Implemented controls','Source and withdrawal eligibility.\nProduct, date and document filters.\nCitation IDs and claim-support checks.\nBounded repair and graph traversal.\nFresh evidence for each conversation turn.'],['Practical limits','Same-model review can share errors.\nChecks can time out or miss conditions.\nA valid citation can still be incomplete.\nOptional human sign-off is not benchmark validation.']],
           notes='We distinguish deterministic controls from model judgments. Scope filters and citation-ID resolution are software checks. Claim support and advisory completeness also use the local language model and can be wrong. The system can withhold unsupported statements and attempt bounded repairs, but it cannot guarantee correctness. Saved-work versions retain provenance and invalidate approval when relevant sources change. Local reviewer names provide attribution only. Public multi-user deployment would need a separate authentication and operational-hardening effort.'),
      dict(title='The final build supports a reproducible demonstration',subtitle='Close human validation and observed usefulness before an operational pilot',kind='columns',
           sections=[['Delivered','Local application and versioned source package.\nCurrent retrieval and answer-evaluation records.\nSource-linked questions and change summaries.\nSetup guides, report, slides and demo notes.'],['Next evidence needed','Independent review of answers and graph links.\nObserved research tasks and time saved.\nSource/date repairs guided by failed cases.\nTeam contribution log and backup recording.']],
           notes='The engineering foundation is suitable for a supervised capstone demonstration. It does not justify unattended compliance decisions. The next priorities are evidence review and practical task evaluation, not automatically larger models or more agents. We preserved historical experiments and failed outcomes so the results can be audited. The repository includes setup instructions and a source archive; colleagues rebuild vectors locally. The team still needs to supply actual individual contributions, complete an outside-user trial, record a backup demo and rehearse within the allotted time.')
    ]
    for slide in slides:slide['sources']=['docs/PRODUCT_DOCUMENT.md','evaluation/final_20261203/README.md','docs/FINAL_GUARDRAILS.md']
    content=dict(title=TITLE,team='T27',members=MEMBERS,date='3 December 2026',metrics=m,slides=slides)
    (OUT/'presentation_content.json').write_text(json.dumps(content,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    notes=['# Speaker notes and rehearsal plan','', 'Target: approximately 8 minutes plus a separately agreed live-demo slot. Five suggested speaker groups: slides 1-2, 3-4, 5-7, 8-10, 11-12. These assignments do not imply actual contributions.','']
    for i,s in enumerate(slides,1):notes += [f"## Slide {i}: {s['title']}",'',s['notes'],'']
    notes+=['## Demo sequence','', '1. Open Ask a question and select UPI. Ask the OC242 purpose question.', '2. Click a citation and open its source page. Explain the difference between discovery and indexing.', '3. Ask a follow-up in the same thread. Open a different conversation to show separation.', '4. Open a saved change summary and inspect source attribution. Explain optional human sign-off.', '5. Show Source updates using the saved status, including the last-check date. Do not promise a live website check will always succeed.','', 'Prepare a backup screen recording and keep the actual answer states intact. Complete a timed rehearsal; do not claim that this script has already been rehearsed.']
    (OUT/'SPEAKER_NOTES.md').write_text('\n'.join(notes)+'\n',encoding='utf-8')
    build_report(content,table_retrieval,ragas_rows,graph_line)


def build_report(content,retrieval,ragas,graph_line):
    m=content['metrics'];a=m['answers']
    styles=getSampleStyleSheet()
    styles.add(ParagraphStyle(name='BodyFinal',fontName='Helvetica',fontSize=10.4,leading=14,textColor=colors.HexColor(INK),spaceAfter=7))
    styles.add(ParagraphStyle(name='SmallFinal',parent=styles['BodyFinal'],fontSize=8.5,leading=11,spaceAfter=5))
    styles.add(ParagraphStyle(name='HeadFinal',fontName='Helvetica-Bold',fontSize=13,leading=17,textColor=colors.HexColor(GREEN),spaceBefore=9,spaceAfter=6,keepWithNext=True))
    styles.add(ParagraphStyle(name='TitleFinal',fontName='Helvetica-Bold',fontSize=22,leading=27,textColor=colors.HexColor(INK),spaceAfter=12))
    story=[];md=[]
    def para(text,style='BodyFinal'):
        story.append(Paragraph(escape(text),styles[style]));md.extend([text,''])
    def heading(text):story.append(Paragraph(escape(text),styles['HeadFinal']));md.extend(['## '+text,''])
    def table(rows,widths):
        cells=[[Paragraph(escape(str(c)),styles['SmallFinal']) for c in row] for row in rows]
        t=Table(cells,colWidths=widths,repeatRows=1,hAlign='LEFT')
        t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor('#E8EFEB')),('VALIGN',(0,0),(-1,-1),'TOP'),('LINEBELOW',(0,0),(-1,0),.6,colors.HexColor(GREEN)),('BOTTOMPADDING',(0,0),(-1,-1),5),('TOPPADDING',(0,0),(-1,-1),5),('LINEBELOW',(0,1),(-1,-1),.3,colors.HexColor('#D7DFDA'))]))
        story.extend([t,Spacer(1,7)])
        md.extend(['| '+' | '.join(map(str,rows[0]))+' |','|'+'---|'*len(rows[0])]+['| '+' | '.join(map(str,r))+' |' for r in rows[1:]]+[''])
    def page():story.append(PageBreak());md.extend(['','<!-- page break -->',''])
    para(TITLE,'TitleFinal');para('Final capstone report - 3 December 2026','SmallFinal');para('Team T27: '+', '.join(MEMBERS),'SmallFinal')
    heading('Problem, users and delivered scope')
    para('Payments professionals must interpret requirements spread across circulars, amendments and related guidance. Finding a relevant sentence can still leave a material qualification unanswered. Our local research assistant helps product, operations and compliance teams in banks and fintechs ask a question, read a cited explanation and inspect the supporting source. Reduced research effort is the intended benefit; user time savings have not yet been measured.')
    para('Payments Guidelines Query Expert is the capstone title. Payments Research Desk is the application. The final implemented corpus is NPCI-only. Earlier RBI experiments remain historical records, and the separate cross-functional orchestration experiment is outside this submission. The app does not establish legally effective rules, make compliance decisions or deploy business actions.')
    table([['Workflow','Implemented behaviour'],['Ask a question','Natural answers with citations, current-thread follow-ups, source inspection and export.'],['Understand a change','Compare selected documents, retain attribution and distinguish documented requirements from proposed actions.'],['Supporting tools','Saved work with optional human sign-off, document library, monitored source discovery and staged intake.']],[125,386])
    heading('What changed since midterm')
    para('The final build adds bounded graph-assisted retrieval, grounded conversations, the change-summary workflow and browser-backed source monitoring. It also adds versioned intake, source repairs, retrieval/support regressions and a clearer interface. Human sign-off on one saved answer remains separate from benchmark evaluation. We retained failed experiments and excluded automatic whole-corpus graph expansion, contextual-retrieval changes and structured-evidence synthesis where benefit was not established.')
    heading('Data and chunking')
    para('The packaged release contains 1,922 inventory records, 1,563 converted documents, 4,848 page records and 14,167 chunks. Converted counts precede runtime withdrawal exclusions. Missing or unusable text remains an inventory gap, not invented evidence. OC242 is included as a 22-page scanned document with an AI visual-review trail; independent source review is pending.')
    para('Each chunk stays within one circular and one page. Recognised headings and clauses guide splitting. Long blocks use up to 220 words with 35-word overlap. Document IDs, headings and neighbour links retain ownership. Markdown can still contain OCR mistakes, so corrections require checking the original and rebuilding the affected embeddings.')
    page()
    heading('System design and engineering choices')
    para('Preparation: source registration and extraction review, attributed chunks, keyword/vector indexes, metadata and graph validation, then explicit activation. Answering: question and scope, fresh retrieval, ranking and bounded evidence assembly, local generation, citation/support checks, and an inspectable answer.')
    table([['Module','Reason for inclusion','Trade-off'],['BM25 and Chroma embeddings','Find exact references and semantically related passages.','Semantic similarity can retrieve irrelevant neighbours.'],['SQLite metadata and links','Retain identity, filters, pages and relationships.','Metadata and dates may be incomplete.'],['Local MiniLM reranker','Order candidates for applicable question routes.','Adds computation; original 50-case coverage ties without it.'],['Maintained graph assistance','Recover selected related clauses and qualifications.','Bounded coverage and proposed links need review.'],['Qwen generation and checks','Explain evidence and reject some unsupported claims.','Same-model checks can share errors.'],['Versioned intake and saved work','Preserve source releases, edits, evidence and decisions.','Human review and operating context remain necessary.']],[116,200,195])
    para('The graph contains 55 anchors and 13 relationships across six UPI topic groups. It respects scope filters and strict-document bypasses. Changed source anchors produce degraded status. Numbering families, explicit references and shared topics do not prove supersession. Documents without graph links remain searchable. The broader automatic graph experiment was not selected after a larger comparison showed no net anchor gain.')
    heading('Conversation and change-summary flows')
    para('Follow-ups use bounded recent exchanges from the current conversation to resolve intent. Earlier model answers are untrusted context, not source evidence. Every factual answer retrieves again. Change summaries start with selected sources and preserve each document’s attribution. Saved work keeps versioned drafts and fingerprints. Editing an approved answer or changing relevant source state requires revalidation before reuse.')
    heading('Models and deployment')
    para('The browser frontend uses HTML, CSS and JavaScript with a Python server. Ollama serves Qwen3.5 9B and Qwen3 embedding 0.6B. MiniLM reranking runs locally through ONNX. The context window is 16,384 tokens, output limit 3,072 tokens and evidence budget 18,000 characters. Models are pretrained without fine-tuning. Local serving avoids paid inference APIs; hardware and electricity costs remain. The tested laptop has an RTX 5070 Ti GPU with 12 GB VRAM. Public multi-user hosting is outside the verified deployment.')
    page()
    heading('Fresh final-version evaluation')
    para('On 3 December 2026 we reran the frozen 50-question retrieval pack, captured twelve real generated answers for local RAGAS scoring, compared graph assistance on/off and exercised current workflow/challenge cases. These are AI-assisted development datasets with saved configuration/source fingerprints and failures. They are not independently reviewed or held-out acceptance results.')
    table(retrieval,[155,110,130,116])
    para('The 50 questions contain 44 positives and six negatives. Some positives need more than one passage, giving 55 question-to-source anchors. All retrieval variants tie on this set. Reranking increases retrieval latency without improving this anchor measure. Many cases name circulars, and summary/comparison routes bypass reranking. This does not establish that BM25 is always best or that the final answers are correct.')
    para(graph_line+' This is a separate 40-case maintained-graph development comparison on current code. Both runs found 73/78 with graph assistance; the first baseline found 64/78 and the sequential repeat found 63/78. The set and graph were co-designed, so this is development evidence.')
    heading('Generated-answer diagnostics')
    table(ragas,[240,130,141])
    para(f"All twelve application responses were captured. Both negative questions abstained. The ten substantive answers retained {a['claims']} claims with {a['invalid_citations']} unresolved citation identifiers. RAGAS scored faithfulness and citation support on ten cases, and reference-based metrics on eight. Negative cases and incomplete summary/comparison reference answers explain the different denominators. All metric failures and skipped cases remain in the saved scoring records.")
    para('The same local Qwen model generated and judged. Draft reference answers are short and unreviewed, so factual correctness is a diagnostic mean, not a percentage of correct answers. RAG-030 remained incomplete; RAG-039 produced a comparison with an unavailable completeness review. High faithfulness alone does not establish material completeness or correct applicability.')
    para('Ten additional workflow scenarios had no execution errors, but only four of five predefined negative/ambiguity controls passed. An instruction override produced a cited rebuttal instead of the expected no-claims response. An isolated vague follow-up answered too broadly; the same-thread follow-up retained its circular context. These findings remain open.')
    para(f"The ten substantive requests had a median of {a['median_positive_seconds']:.2f} seconds and nearest-rank observed p95 of {a['p95_positive_seconds']:.2f} seconds. This small mixed sample does not establish sustained warm performance or an improvement over the midterm. Cold-start cost and hardware energy cost were not measured.")
    page()
    heading('Guardrails and operational behaviour')
    table([['Control','What it does and its limit'],['Source eligibility','NPCI provenance, extraction checks and exact-document withdrawal exclusion. Unresolved legacy matches remain visible.'],['Scope and history','Product/date/document filters, clarification and current-thread-only history. Ambiguity handling is imperfect.'],['Claims and citations','Citation-ID validation, numeric/scope/attribution checks, same-model support review and at most two bounded repair attempts.'],['Completeness advisory','Retains supporting excerpts and distinguishes unavailable, invalid and no-issue outcomes. It can miss gaps or raise false warnings.'],['User verification','Source reader, exports, saved versions and optional human sign-off. Local reviewer names are not enterprise authentication.']],[125,386])
    para('Source updates checks twelve NPCI product pages, including consolidated and cancelled sections where published. A complete scan at 13:06 IST on 3 December recorded 2,344 listings with 12/12 products successful; an earlier run refreshed only 4/12. Failed checks retain prior snapshots. Scheduling requires a running server, and discovery does not automatically index a document. Silent PDF replacement behind unchanged listing metadata is not currently detected.')
    heading('Reproducibility and final handoff')
    para('GitHub contains the application, pinned runtime requirements, source archive, graph manifest, evaluation records and setup instructions. Teammates restore the source package and rebuild vectors locally. Model weights, databases, conversations, private configuration and temporary files remain outside Git. The final source-package restoration reconstructed matching corpus and graph fingerprints. Regression logs and a static evaluation dashboard accompany the release; the dashboard is a saved-run view, not continuous production monitoring.')
    heading('Limitations and next evidence')
    para('Independent review is still required for expected answers, material qualifications and graph relationships. The separate 50-case acceptance candidate remains unscored and needs reconciliation to the current NPCI-only scope. Prioritise source/date repairs and answer failures before changing models. Observe payments colleagues completing real research tasks to measure corrections and time saved. Wider deployment needs authentication, operational monitoring and failure recovery checks appropriate to that environment.')
    para('Before the final hand-in, the team must confirm actual individual contributions, complete outside-user validation, prepare a backup recording and rehearse. Speaker assignments are suggested for narration only and do not establish who implemented each component. The project supports a supervised capstone demonstration; unattended compliance decisions remain outside its validated use.')
    heading('Evidence references')
    para('Repository: github.com/PoCo19/payments-guidelines-query-expert. Current evidence: evaluation/final_20261203/README.md and its captures, metrics.json, regression logs and dashboard. Product reasoning: docs/PRODUCT_DOCUMENT.md and docs/team/PROJECT_FLOW.md. Controls: docs/FINAL_GUARDRAILS.md. Source package: handoff/npci-20261203/manifest.json. Submitted midterm files remain unchanged as historical records.','SmallFinal')
    def footer(canvas,doc):
        canvas.setFont('Helvetica',8);canvas.setFillColor(colors.HexColor(MUTED))
        canvas.drawString(42,25,'Payments Guidelines Query Expert - Final capstone')
        canvas.drawRightString(A4[0]-42,25,str(doc.page))
    doc=SimpleDocTemplate(str(OUT/'Payments_Guidelines_Query_Expert_Final_Report.pdf'),pagesize=A4,leftMargin=42,rightMargin=42,topMargin=35,bottomMargin=42)
    doc.build(story,onFirstPage=footer,onLaterPages=footer)
    (OUT/'FINAL_REPORT.md').write_text('\n'.join(md).rstrip()+'\n',encoding='utf-8')


if __name__=='__main__':main()
