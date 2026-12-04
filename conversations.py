"""Bounded research threads. Conversation context selects questions, never facts."""
import contextlib
import datetime as dt
import json
import re
import sqlite3
import time
import uuid
from pathlib import Path
from model_transport import local_json
import openai_model
from conversation_context import resolver_messages, validate_point_amounts, OUTPUT_TOKENS

FIELDS = ('query','entity','answer_style','fiscal_year','document_ids','method','series','cutoff','mode','scope','feature','route','rerank','model_provider')


def stamp(): return dt.datetime.now(dt.timezone.utc).isoformat()


def clarification(text):
    return dict(answer=text,answer_blocks=[],answer_style='auto',formatting_source='none',mode='generate',
        sources=[],claims=[],warnings=[],claim_checks=[],flagged_claims=[],abstained=True,elapsed_ms=0,
        retrieval_trace=dict(route='conversation_clarification',notes=[],reranker={},document_coverage={}))


def explicit_context(engine,query,previous):
    """Resolve literal user references before asking a model to interpret prose.

    These are linguistic substitutions, not rules about circular contents.
    Feature vocabulary comes from the existing corpus registry. Only text the
    user actually wrote is reused; source/answer text is never inserted here.
    """
    # Answer references must reach the answer-aware resolver, even when they
    # contain no pronoun (for example "Explain point 2" or "Why?").
    if re.search(r"\b(?:your|the|previous|last|earlier|above)\s+(?:(?:first|second|third|fourth|fifth|last|\d+)\s+)?(?:answer|response|explanation|point|bullet|paragraph|row|table)\b|\b(?:point|bullet|paragraph|row)\s+(?:\d+|one|two|three|four)\b|\b(?:first|second|third|fourth|fifth|tenth|last|\d+(?:st|nd|rd|th))\s+(?:point|bullet|paragraph|row)\b|\byou\s+(?:said|mentioned|wrote|mean)\b|^(?:what|how) about\b|^(?:why|how|tell me more|explain further|elaborate)[?.! ]*$",query,re.I):return None
    from product_scope import ALIASES
    product=lambda text:[name for name,pattern in ALIASES.items() if re.search(pattern,text,re.I)]
    refs=lambda text:list(dict.fromkeys(m.group(0) for m in re.finditer(r'\b(?:OC\s*(?:No\.?\s*)?|circular\s*(?:No\.?\s*)?)[- ]*\d+[A-Za-z]*\b',text,re.I)))
    current_products=product(query);prior_products=product(previous)
    current_refs=refs(query);prior_refs=refs(previous)
    # Explicit new products and non-referential questions need no rewrite call.
    if current_products and not re.search(r'\b(?:that|this|previous|earlier|it|its|those|these)\b',query,re.I):return query,'','standalone'
    if current_refs and not re.search(r'\b(?:that|this|previous|earlier|it|its|those|these)\b',query,re.I):
        return ((prior_products[0]+': '+query) if len(prior_products)==1 and not current_products else query),'','reference_context'
    doc_pronoun=r'\b(?:that|this|the same|the previous|the earlier)\s+(?:circular|document|guideline)\b'
    if re.search(doc_pronoun,query,re.I):
        if len(prior_refs)!=1:return '', 'Which circular or document do you mean?', 'clarify'
        name=(' '.join(prior_products)+' ' if len(prior_products)==1 else '')+prior_refs[0]
        return re.sub(doc_pronoun,name,query,flags=re.I),'','reference_context'
    if re.fullmatch(r'(?:please\s+)?(?:put|show|present|explain|summarise|summarize|rewrite)\s+(?:it|that|this|the answer)\s+(?:in|as|using|with)\s+.{1,60}[.!?]?',query,re.I):
        return previous+'\nPresentation request: '+query,'','presentation_context'
    pronoun=r'\b(?:its|it|this feature|that feature|this product|that product)\b'
    if re.search(pronoun,query,re.I):
        rules=getattr(getattr(engine,'registry',None),'rules',[])
        mentions=list(dict.fromkeys(m.group(0) for rule in rules if rule.get('pattern') for m in re.finditer(rule['pattern'],previous,re.I)))
        if len(mentions)==1 and not prior_refs:
            topic=mentions[0]
            return re.sub(pronoun,lambda m:topic+("'s" if m.group(0).lower()=='its' else ''),query,flags=re.I),'','topic_context'
    if not re.search(r'\b(?:that|this|previous|earlier|it|its|those|these|same)\b|^(?:and|also|what about|how about)\b',query,re.I):return query,'','standalone'
    return None


def resolve_question(engine, request, turns, context_info=None):
    """Use bounded questions/answers to interpret intent; retrieve facts again."""
    if context_info is None:context_info={}
    query=request['query']
    completed=[t for t in turns if t['status']=='completed']
    history=completed[-4:]
    if not history: return query, '', 'standalone'
    previous=history[-1]
    choice=previous.get('result',{}).get('retrieval_trace',{}).get('clarification',{})
    if query in choice.get('options',[]):
        if request.get('series') and request['series'] != query:
            return '', 'Your reply conflicts with the selected product. Choose the intended product filter.', 'clarify'
        request['series']=query
        return previous['request']['query'], '', 'clarification_choice'
    # Changing filters starts a fresh scope. Do not inject old product/document names.
    scope_keys=('series','document_ids','cutoff','fiscal_year','feature','entity','scope')
    if any(request.get(k) != previous['request'].get(k) for k in scope_keys):
        return query, '', 'scope_changed'
    # Do not resurrect messages from an earlier, different filter scope.
    same_scope=[]
    for turn in reversed(history):
        if any(request.get(k)!=turn['request'].get(k) for k in scope_keys):break
        same_scope.append(turn)
    history=list(reversed(same_scope))
    literal=explicit_context(engine,query,previous['resolved_query'] or previous['request']['query'])
    if literal and literal[2]=='clarify' and previous.get('result',{}).get('claims'):
        literal=None  # The referenced document may have first appeared in the answer.
    if literal:
        if len(literal[0])>2000:return '', 'Please restate the follow-up as a shorter complete question.', 'clarify'
        return literal
    schema=dict(type='object',properties={
        'decision':dict(type='string',enum=['standalone','followup','clarify']),
        'question':dict(type='string'),'clarification':dict(type='string')},
        required=['decision','question','clarification'],additionalProperties=False)
    try:
        messages,info,reference_text=resolver_messages(query,history,engine.config.get('context_length',16384),getattr(engine,'fingerprint',None))
        info['history_truncated']=info['history_truncated'] or len(completed)>len(history)
        context_info.update(info)
    except (ValueError,TypeError):
        return '', 'This follow-up does not fit the available context. Please ask a shorter, complete question.', 'context_unavailable'
    if not info['history_turns']:
        return '', 'The earlier exchange does not fit this context window. Which topic or point should I explain?', 'context_unavailable'
    payload=dict(model=engine.config.get('generation_model'),stream=False,think=False,format=schema,
        messages=messages,options=dict(temperature=0,num_ctx=engine.config.get('context_length',16384),num_predict=OUTPUT_TOKENS))
    try:
        base=engine.config.get('ollama_url','http://127.0.0.1:11434').rstrip('/')
        from urllib.parse import urlsplit
        u=urlsplit(base)
        if u.scheme!='http' or u.hostname not in ('localhost','127.0.0.1','::1'): raise ValueError('Local model required')
        if request.get('mode')=='generate' and request.get('model_provider')=='openai':
            raw=openai_model.complete(payload,timeout=12)
        else:
            raw=local_json(base+'/api/chat',payload,timeout=12)
        context_info.update(prompt_tokens=raw.get('prompt_eval_count'),output_tokens=raw.get('eval_count'))
        data=json.loads(raw['message']['content'])
        if data.get('decision')=='standalone': return query,'','standalone'
        if data.get('decision')=='clarify':
            question=str(data.get('clarification') or '')
            if not question.endswith('?') or len(question)>220:question='Which document, feature or limit do you mean?'
            return '',question,'clarify'
        resolved=data.get('question','')
        if data.get('decision')!='followup' or not isinstance(resolved,str) or not 1<=len(resolved)<=2000: raise ValueError('Invalid resolution')
        user_text=query+' '+reference_text
        if set(re.findall(r'\d+[A-Za-z]*',resolved))-set(re.findall(r'\d+[A-Za-z]*',user_text)):
            raise ValueError('Resolver introduced a new number or reference')
        validate_point_amounts(query,resolved,reference_text)
        if info['answer_parts']:
            # A rewrite can quote an earlier assertion. Keep it a hypothesis;
            # the normal engine must retrieve and check all factual statements.
            resolved+='\nOriginal follow-up: '+query
            resolved+='\nVerify against the current source evidence; do not assume any premise from the earlier AI answer is correct.'
            if len(resolved)>2000:raise ValueError('Resolved follow-up exceeds the query budget')
        return resolved,'','followup'
    except (OSError,ValueError,KeyError,TypeError):
        return '', 'I could not safely resolve this follow-up. Start a new conversation with the complete question, or retry when the selected model is available.', 'resolution_unavailable'


class ConversationStore:
    def __init__(self,path):
        self.path=Path(path);self.path.parent.mkdir(parents=True,exist_ok=True)
        with self.db() as db:
            db.executescript('''
            CREATE TABLE IF NOT EXISTS conversations(id TEXT PRIMARY KEY,title TEXT,created TEXT,updated TEXT,revision INTEGER);
            CREATE TABLE IF NOT EXISTS conversation_turns(id TEXT PRIMARY KEY,thread TEXT,ordinal INTEGER,status TEXT,body TEXT,
              UNIQUE(thread,ordinal));
            ''')

    @contextlib.contextmanager
    def db(self):
        db=sqlite3.connect(self.path,timeout=15);db.row_factory=sqlite3.Row
        try:
            with db: yield db
        finally: db.close()

    def recover(self):
        # Called once on application startup, never by ordinary reads.
        with self.db() as db:
            for row in db.execute("SELECT * FROM conversation_turns WHERE status='running'").fetchall():
                body=json.loads(row['body']);body['error']='Interrupted by server restart. Previous answers preserved; send the question again.'
                db.execute("UPDATE conversation_turns SET status='failed',body=? WHERE id=?",(json.dumps(body),row['id']))

    def create(self):
        key=uuid.uuid4().hex
        with self.db() as db: db.execute('INSERT INTO conversations VALUES(?,?,?,?,0)',(key,'New conversation',stamp(),stamp()))
        return self.get(key)

    def list(self):
        with self.db() as db:return [dict(r) for r in db.execute('SELECT * FROM conversations ORDER BY updated DESC LIMIT 100')]

    def runtime_stats(self):
        with self.db() as db:
            db.execute('BEGIN')
            totals = dict(db.execute('''
                SELECT COUNT(*) AS started,
                       COUNT(CASE WHEN status='running' THEN 1 END) AS running,
                       COUNT(CASE WHEN status='failed' OR json_extract(body,'$.result.response_status')='model_unavailable' THEN 1 END) AS failed,
                       COUNT(CASE WHEN status='completed' AND COALESCE(json_extract(body,'$.result.response_status'),'')!='model_unavailable' THEN 1 END) AS completed
                FROM conversation_turns
            ''').fetchone())
            recent = [dict(row) for row in db.execute('''
                WITH attempts AS (
                    SELECT t.rowid AS sequence, t.thread, t.id, t.ordinal, t.status, t.body,
                           ROW_NUMBER() OVER (
                               PARTITION BY t.thread, lower(trim(json_extract(t.body,'$.request.query')))
                               ORDER BY t.ordinal
                           ) AS attempt
                    FROM conversation_turns AS t
                )
                SELECT a.thread, a.id, c.title, a.ordinal, a.status, a.attempt,
                       json_extract(a.body,'$.created') AS started,
                       json_extract(a.body,'$.result.response_status') AS outcome,
                       json_extract(a.body,'$.total_seconds') AS seconds,
                       COALESCE(json_extract(a.body,'$.result.model_provider'),
                                json_extract(a.body,'$.request.model_provider')) AS provider
                FROM attempts AS a JOIN conversations AS c ON c.id=a.thread
                ORDER BY a.sequence DESC LIMIT 20
            ''')]
        return dict(totals=totals,recent=recent)

    def get(self,key):
        with self.db() as db:
            row=db.execute('SELECT * FROM conversations WHERE id=?',(key,)).fetchone()
            if not row:raise ValueError('Conversation not found')
            item=dict(row);item['turns']=[]
            for r in db.execute('SELECT * FROM conversation_turns WHERE thread=? ORDER BY ordinal',(key,)):
                item['turns'].append(dict(json.loads(r['body']),id=r['id'],status=r['status'],ordinal=r['ordinal']))
            return item

    def delete(self,key):
        with self.db() as db:
            db.execute('BEGIN IMMEDIATE')
            if db.execute("SELECT 1 FROM conversation_turns WHERE thread=? AND status='running'",(key,)).fetchone():raise ValueError('Wait for the answer to finish before deleting.')
            db.execute('DELETE FROM conversation_turns WHERE thread=?',(key,));db.execute('DELETE FROM conversations WHERE id=?',(key,))
        return dict(deleted=True)

    def answer(self,engine,payload):
        key=payload.get('conversation_id','');item=self.get(key)
        request={k:payload[k] for k in FIELDS if k in payload}
        provider=openai_model.validate_provider(request.get('model_provider','local'))
        cloud=request.get('mode')=='generate' and provider=='openai'
        if cloud and not openai_model.model_name():
            raise ValueError('Configure OPENAI_API_KEY and OPENAI_CHAT_MODEL on the server, then restart.')
        query=request.get('query','')
        if not isinstance(query,str) or not 1<=len(query.strip())<=2000:raise ValueError('Enter a question of 1–2,000 characters.')
        request['query']=query.strip()
        turn_id=uuid.uuid4().hex
        body=dict(request=request,created=stamp(),resolved_query='',corpus_fingerprint=engine.fingerprint,
            model=openai_model.model_name() if cloud else engine.config.get('generation_model'),graph_fingerprint=getattr(getattr(engine,'evidence_graph',None),'fingerprint',None))
        with self.db() as db:
            db.execute('BEGIN IMMEDIATE')
            current=db.execute('SELECT revision FROM conversations WHERE id=?',(key,)).fetchone()
            if not current or current['revision']!=payload.get('conversation_revision'):raise ValueError('Conversation changed. Reopen it before sending.')
            if db.execute("SELECT 1 FROM conversation_turns WHERE thread=? AND status='running'",(key,)).fetchone():raise ValueError('An answer is already running.')
            db.execute('INSERT INTO conversation_turns VALUES(?,?,?,?,?)',(turn_id,key,len(item['turns'])+1,'running',json.dumps(body)))
            db.execute('UPDATE conversations SET revision=revision+1,title=?,updated=? WHERE id=?',(item['title'] if item['turns'] else query[:90],stamp(),key))
        started=time.monotonic()
        try:
            context_info={}
            resolved,question,decision=resolve_question(engine,request,item['turns'],context_info)
            body['conversation_context']=context_info
            body.update(resolved_query=resolved,resolution=decision,resolution_seconds=round(time.monotonic()-started,3))
            result=clarification(question) if question else engine.answer(dict(request,query=resolved))
            if item['turns'] and item['turns'][-1].get('corpus_fingerprint')!=engine.fingerprint:
                result['warnings'].append('The library changed since the previous turn. This answer uses the current library; earlier source snapshots remain saved.')
            body['model']=result.get('generation_model',body['model'])
            body.update(result=result)
            status='completed'
        except Exception as exc:
            body['error']='Answer failed: '+type(exc).__name__+'. Retry the question; earlier turns are preserved.';status='failed'
            raise
        finally:
            body['total_seconds']=round(time.monotonic()-started,3)
            with self.db() as db:
                db.execute('UPDATE conversation_turns SET status=?,body=? WHERE id=?',(status,json.dumps(body,ensure_ascii=False),turn_id))
        result['conversation']=dict(id=key,revision=item['revision']+1,turn_id=turn_id,resolved_query=resolved,resolution=decision,context=context_info)
        return result

    def export(self,key):
        item=self.get(key);lines=['# '+item['title'],'','Research conversation; automated checks are not independent verification.']
        for t in item['turns']:
            lines+=['',f"## Turn {t['ordinal']}",'',t['request']['query'],'', 'Resolved question: '+t.get('resolved_query',''),
                'Corpus: '+t.get('corpus_fingerprint',''),'Status: '+t['status'],'']
            result=t.get('result',{})
            from answer_format import answer_markdown
            # Existing answer text is retained; citations are scoped to this turn.
            lines += ['Answer status: '+str(result.get('response_status') or t.get('resolution','')),
                result.get('answer',''),answer_markdown(result) if result.get('claims') else t.get('error',''),'']
            for s in result.get('sources',[]):lines += [f"### {s['citation']} — {s.get('title','')} (page {s.get('page','')})",s.get('source_url') or '',s.get('text',''),'']
            lines += result.get('warnings',[])
        return '\n'.join(lines)
