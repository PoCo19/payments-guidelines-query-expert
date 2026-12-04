"""Local model HTTP requests with a connection-wide deadline.

The timer closes the actual socket, including stalled headers/body reads. It
cannot run while the OS suspends the process; late results are still rejected.
"""
import http.client
import json
import socket
import threading
import time
from urllib.parse import urlsplit


def local_json(url, payload=None, timeout=30):
    parsed=urlsplit(url)
    if (parsed.scheme!='http' or parsed.hostname not in ('127.0.0.1','localhost','::1')
            or parsed.username or parsed.password or parsed.fragment):
        raise ValueError('Local HTTP model endpoints only')
    target=parsed.path or '/'
    if parsed.query:target+='?'+parsed.query
    return _json_request(http.client.HTTPConnection(parsed.hostname,parsed.port or 80,timeout=timeout),
                         target,payload,timeout,{},'Local model')


def openai_json(payload,key,timeout):
    connection=http.client.HTTPSConnection('api.openai.com',timeout=timeout)
    return _json_request(connection,'/v1/chat/completions',payload,timeout,
                         {'Authorization':'Bearer '+key},'OpenAI API')


def _json_request(connection,target,payload,timeout,headers,label):
    if timeout<=0:raise TimeoutError('Model request budget exhausted')
    started=time.monotonic();expired=threading.Event()
    timer=None
    try:
        connection.connect()
        transport=connection.sock
        def cancel():
            expired.set()
            try:transport.shutdown(socket.SHUT_RDWR)
            except OSError:pass
            transport.close()
        remaining=timeout-(time.monotonic()-started)
        if remaining<=0:raise TimeoutError('Model connection exceeded its time budget')
        timer=threading.Timer(remaining,cancel);timer.daemon=True;timer.start()
        body=None if payload is None else json.dumps(payload).encode('utf-8')
        connection.request('GET' if payload is None else 'POST',target,body,
                           {'Content-Type':'application/json',**headers})
        response=connection.getresponse()
        data=response.read()
        if expired.is_set() or time.monotonic()-started>timeout:
            raise TimeoutError('Model request exceeded its time budget')
        if response.status>=300:
            raise OSError(f'{label} HTTP {response.status}')
        return json.loads(data)
    except Exception as exc:
        if expired.is_set():raise TimeoutError('Model request exceeded its time budget') from exc
        raise
    finally:
        if timer is not None:
            timer.cancel();timer.join()
        connection.close()
