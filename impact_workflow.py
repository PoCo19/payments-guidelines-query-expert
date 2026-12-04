"""Route change briefs through evidence checks before human sign-off."""
from time import perf_counter
from typing import TypedDict

from langgraph.graph import END, START, StateGraph


class BriefState(TypedDict, total=False):
    result: dict
    reason: str
    missing_documents: list[str]


MESSAGES = {
    'clarification_needed': 'Clarify the request and regenerate the change brief.',
    'model_unavailable': 'Check the selected model service and regenerate. Available excerpts are shown below.',
    'missing_comparison_evidence': 'The brief was withheld because cited evidence did not cover every selected document. Inspect the selected sources and revise the request or start a comparison with a better baseline.',
    'incomplete_comparison': 'The brief was withheld because the answer checks found a possible material gap. Inspect the sources, revise the request if needed, and regenerate.',
    'no_supported_comparison': 'The brief was withheld because no supported comparison was available. Inspect the sources and regenerate with a narrower request.',
}


def run_change_brief(answer, request):
    """Run once per saved draft version. WorkStore owns durable human review."""
    stages = []

    def measured(node):
        def run(state):
            started = perf_counter()
            update = node(state)
            stages.append(dict(node=node.__name__, elapsed_ms=round((perf_counter()-started)*1000, 2)))
            return update
        return run

    def draft_comparison(state):
        return {'result': answer(request)}

    def check_evidence(state):
        result = state['result']
        status = result.get('response_status')
        if status in ('clarification_needed', 'model_unavailable'):
            return {'reason': status}
        if status == 'incomplete':
            return {'reason': 'incomplete_comparison'}
        if status != 'draft' or result.get('abstained') or not result.get('claims'):
            return {'reason': 'no_supported_comparison'}
        sources = {s['citation']: s['document_id'] for s in result['sources']
                   if s.get('generation_eligible') is not False}
        claim_citations = [set(claim.get('sources', [])) for claim in result['claims']]
        if any(not citations or not citations <= sources.keys() for citations in claim_citations):
            return {'reason': 'no_supported_comparison'}
        cited_documents = {sources[citation] for citations in claim_citations for citation in citations}
        missing = [doc for doc in request['document_ids'] if doc not in cited_documents]
        if missing:
            return {'reason': 'missing_comparison_evidence', 'missing_documents': missing}
        return {'reason': 'ready_for_human_review'}

    def hold_brief(state):
        result = state['result']
        return {'result': dict(
            answer=MESSAGES[state['reason']], claims=[], answer_blocks=[],
            response_status=state['reason'], abstained=True,
            **{key:result[key] for key in ('model_provider','generation_model','retrieval_mode') if key in result},
            sources=result.get('sources', []), timing=result.get('timing'),
            warnings=result.get('warnings', []),
            coverage_check={'status': (result.get('coverage_check') or {}).get('status')},
            retrieval_trace={key: result.get('retrieval_trace', {})[key]
                             for key in ('clarification', 'ambiguities')
                             if key in result.get('retrieval_trace', {})},
        )}

    graph = StateGraph(BriefState)
    for node in (draft_comparison, check_evidence, hold_brief):
        graph.add_node(node.__name__, measured(node))
    graph.add_edge(START, 'draft_comparison')
    graph.add_edge('draft_comparison', 'check_evidence')
    graph.add_conditional_edges('check_evidence',
        lambda state: END if state['reason'] == 'ready_for_human_review' else 'hold_brief',
        [END, 'hold_brief'])
    graph.add_edge('hold_brief', END)
    state = graph.compile().invoke({})
    return dict(state['result'], change_brief_workflow=dict(
        version=1, outcome=state['reason'], stages=stages,
        missing_documents=state.get('missing_documents', [])))
