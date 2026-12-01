"""Bounded NPCI collection through a normal isolated Chromium browser.

Section names/keys come from NPCI metadata, never an AI classification.
No stealth flags, personal profiles, CAPTCHA handling or external proxies.
"""
import base64
import json
import re
import time
import urllib.error
from urllib.parse import urlencode
from npci_scope import official_url

ORIGIN='https://www.npci.org.in'
SECTION_NAMES={'circulars':'circulars','consolidated circulars':'consolidated',
               'circular':'circulars','consolidated circular':'consolidated',
               'withdrawn circulars':'cancelled','cancelled circulars':'cancelled',
               'canceled circulars':'cancelled','withdrawn circular':'cancelled',
               'cancelled circular':'cancelled'}


def sections_from_metadata(value):
    data=value.get('data')
    if value.get('status')!=200 or not isinstance(data,list) or len(data)!=1:
        raise ValueError('NPCI page metadata unavailable; section coverage is unverified')
    tabs=data[0].get('tabDetails')
    if not isinstance(tabs,list) or not tabs:raise ValueError('NPCI section metadata changed')
    sections=[];ignored=[]
    for tab in tabs:
        name=str(tab.get('tabName','')).strip()
        kind=SECTION_NAMES.get(name.casefold())
        if not kind:
            if 'circular' in name.casefold():raise ValueError('Unrecognised circular section: '+name)
            ignored.append(name);continue
        key=tab.get('tabKey')
        if key is not None and (not isinstance(key,str) or not re.fullmatch(r'[a-z0-9-]{1,100}',key)):
            raise ValueError('Invalid NPCI tab key')
        if kind!='circulars' and not key:raise ValueError('Section is missing its explicit NPCI tab key')
        sections.append(dict(section=kind,label=name,tab_key=key,is_default=not sections))
    if not any(s['section']=='circulars' for s in sections):raise ValueError('Regular circular section not found')
    if len({s['section'] for s in sections})!=len(sections):raise ValueError('Duplicate NPCI section labels')
    return sections,ignored


def collect_sections(product,get_json):
    """All dates, all pages of every supported section; all-or-nothing per product."""
    meta=get_json(f'{ORIGIN}/api/circulars-and-notifications-page/{product}?locale=en')
    sections,ignored=sections_from_metadata(meta)
    records={};evidence=[]
    for section in sections:
        params=dict(pageNum=1,size=100,sort='desc',locale='en')
        if section['tab_key']:
            params.update(tab=section['tab_key'],isDefaultTab=str(section['is_default']).lower())
        total=None;size=100;seen=set();section_rows=[];page=1
        while True:
            params.update(pageNum=page,size=size)
            url=f'{ORIGIN}/api/circulars/{product}?'+urlencode(params)
            reply=get_json(url);data=reply.get('data',{})
            if reply.get('status')!=200 or not isinstance(data,dict):raise ValueError('NPCI section response is not successful')
            count=data.get('totalCount');page_size=data.get('size');files=data.get('files')
            if (type(count) is not int or not 0<=count<=10000 or type(page_size) is not int or
                not 1<=page_size<=100 or data.get('pageNum')!=page or not isinstance(files,list)):
                raise ValueError('Invalid NPCI section pagination')
            if total is None:total=count;size=page_size
            if count!=total or page_size!=size or len(files)!=min(size,max(0,total-(page-1)*size)):
                raise ValueError('NPCI listing changed or page incomplete; retry later')
            evidence.append(dict(url=url,response=reply))
            for row in files:
                if not isinstance(row,dict) or row.get('id') is None:raise ValueError('Missing NPCI document identity')
                key=str(row['id'])
                if key in seen:raise ValueError('Repeated document across NPCI pages')
                seen.add(key);section_rows.append(row)
                if key not in records:records[key]=dict(row,sections=[])
                elif {k:v for k,v in records[key].items() if k!='sections'}!=row:
                    raise ValueError('Document changed between sections; retry later')
                records[key]['sections'].append(section['section'])
            if len(seen)>=total:break
            page+=1
        section['count']=len(section_rows)
    if not records:raise ValueError('No circulars found across published sections; inspect source')
    return dict(connector='playwright-sections-v1',items=list(records.values()),item_count=len(records),
                sections=sections,ignored_sections=ignored,metadata=meta,responses=evidence)


class BrowserCollector:
    def __init__(self,channel='chrome'):self.channel=channel
    def __enter__(self):
        from playwright.sync_api import sync_playwright
        self.runtime=sync_playwright().start()
        try:
            self.browser=self.runtime.chromium.launch(channel=self.channel,headless=True)
            self.context=self.browser.new_context(accept_downloads=True,service_workers='block')
            self.context.route('**/*',lambda route: route.continue_() if official_url(route.request.url) else route.abort())
            self.page=self.context.new_page();self.deadline=time.monotonic()+90;self.last_request=0
            return self
        except Exception:
            self.runtime.stop();raise
    def __exit__(self,*args):
        try:self.browser.close()
        finally:self.runtime.stop()
    def get_json(self,url):
        if not official_url(url):raise ValueError('Only official NPCI HTTPS sources allowed')
        for attempt in range(2):
            delay=1-(time.monotonic()-self.last_request)
            if delay>0:time.sleep(delay)
            remaining=self.deadline-time.monotonic()
            if remaining<=0:raise TimeoutError('Product collection exceeded 90 seconds')
            self.last_request=time.monotonic()
            response=self.page.goto(url,wait_until='domcontentloaded',timeout=min(25000,int(remaining*1000)))
            if not response:raise ValueError('NPCI returned no browser response')
            if response.status in (502,503,504) and not attempt:
                time.sleep(3);continue
            if response.status!=200:raise urllib.error.HTTPError(url,response.status,'NPCI browser request failed',{},None)
            raw=response.body()
            if len(raw)>5*1024*1024:raise ValueError('NPCI listing exceeds size limit')
            return json.loads(raw)
    def collect(self,product):
        self.deadline=time.monotonic()+90
        return collect_sections(product,self.get_json)
    def download(self,url,limit=10*1024*1024,product='upi'):
        if not official_url(url):raise ValueError('Only official NPCI HTTPS sources allowed')
        # Establish the official origin without loading unrelated website scripts.
        if not re.fullmatch(r'[a-z0-9-]+',product):raise ValueError('Invalid product')
        self.get_json(ORIGIN+'/api/circulars-and-notifications-page/'+product+'?locale=en')
        result=self.page.evaluate('''async ({url,limit})=>{
          const r=await fetch(url,{redirect:'error',signal:AbortSignal.timeout(25000)});
          if(!r.ok)throw Error('NPCI download HTTP '+r.status);
          const reader=r.body.getReader();let chunks=[],size=0;
          for(;;){const {value,done}=await reader.read();if(done)break;size+=value.length;
            if(size>limit){await reader.cancel();throw Error('PDF exceeds download size limit');}chunks.push(value);}
          let text='';for(const chunk of chunks)for(let i=0;i<chunk.length;i+=8192)text+=String.fromCharCode(...chunk.subarray(i,i+8192));
          return btoa(text);
        }''',dict(url=url,limit=limit))
        raw=base64.b64decode(result,validate=True)
        if len(raw)>limit or not raw.startswith(b'%PDF-'):raise ValueError('NPCI did not return an eligible PDF')
        return raw
