"""Server-side OpenAI generation with the same JSON contract as Ollama."""
import json
import os
import re
from functools import lru_cache
from pathlib import Path

from model_transport import openai_json


@lru_cache(maxsize=1)
def settings():
    from dotenv import dotenv_values
    values = dotenv_values(Path(__file__).resolve().with_name('.env'), interpolate=False)
    key, model = ((os.environ.get(name) or values.get(name) or '').strip()
                  for name in ('OPENAI_API_KEY', 'OPENAI_CHAT_MODEL'))
    if model.startswith('sk-') or model == key or not re.fullmatch(r'[a-zA-Z0-9][a-zA-Z0-9._:-]{0,119}',model):
        model = ''
    return key, model


def model_name():
    key, model = settings()
    return model if key and model else None


def validate_provider(value):
    if value not in ('local', 'openai'):
        raise ValueError('Choose Local Ollama or OpenAI API.')
    return value


def complete(payload, timeout):
    key, model = settings()
    if not key or not model:
        raise OSError('OpenAI API is not configured')
    messages = payload.get('messages') or [
        {'role': 'system', 'content': payload['system']},
        {'role': 'user', 'content': payload['prompt']},
    ]
    # Existing prompts and validators use schemas with optional properties.
    # JSON mode keeps those contracts without making the properties mandatory.
    messages = [{'role': 'system', 'content': 'Return one JSON object matching this schema: ' +
                 json.dumps(payload['format'], ensure_ascii=False)}, *messages]
    try:
        data = openai_json(dict(model=model, messages=messages, store=False,
                                response_format={'type': 'json_object'},
                                max_completion_tokens=payload['options']['num_predict']), key, timeout)
    except TimeoutError:
        raise TimeoutError('OpenAI API request exceeded its time budget') from None
    except (OSError, ValueError):
        raise OSError('OpenAI API request failed') from None
    try:
        choice = data['choices'][0]
        message = choice['message']
        content = message.get('content')
        if message.get('refusal') or not isinstance(content, str) or choice.get('finish_reason') != 'stop':
            raise ValueError
        if not isinstance(json.loads(content), dict):
            raise ValueError
        usage = data.get('usage') or {}
    except (IndexError, KeyError, TypeError, ValueError, AttributeError):
        raise OSError('OpenAI did not return a complete JSON response') from None
    return dict(response=content, message={'content': content}, done_reason='stop',
                prompt_eval_count=usage.get('prompt_tokens'), eval_count=usage.get('completion_tokens'),
                provider_model=data.get('model') or model)
