#!/usr/bin/env python3
import json
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SCENE_PATH = Path('/mnt/data-drive/test vault/book 01/chapter 001/scene_01/scene_01.md')
MODEL = 'qwen3.5:9b'
SOURCE_SHA256 = 'b649ece73f9ad052102d82d3fc54591b6fc1ec8c40b1c1dec5d510c86af49529'

schema = json.loads((ROOT / 'scene-facts.schema.json').read_text())
prompt = (ROOT / 'prompt.md').read_text()
scene = SCENE_PATH.read_text()

payload = {
    'model': MODEL,
    'messages': [
        {'role': 'system', 'content': prompt},
        {'role': 'user', 'content': f'SOURCE START\n{scene}\nSOURCE END'},
    ],
    'stream': False,
    'think': False,
    'format': schema,
    'options': {
        'temperature': 0,
        'seed': 42,
        'num_ctx': 16384,
        'num_predict': 4096,
    },
}

request = urllib.request.Request(
    'http://127.0.0.1:11434/api/chat',
    data=json.dumps(payload).encode(),
    headers={'Content-Type': 'application/json'},
)
started = time.time()
with urllib.request.urlopen(request, timeout=1200) as response:
    raw = json.loads(response.read())
elapsed = time.time() - started

content = raw['message']['content']
contract = json.loads(content)

(ROOT / 'ollama-response.json').write_text(
    json.dumps(raw, indent=2, ensure_ascii=False) + '\n'
)
(ROOT / 'scene_01.contract.experimental.json').write_text(
    json.dumps(contract, indent=2, ensure_ascii=False) + '\n'
)
metadata = {
    'model': raw.get('model'),
    'ollama_created_at': raw.get('created_at'),
    'done_reason': raw.get('done_reason'),
    'elapsed_wall_seconds': round(elapsed, 3),
    'total_duration_ns': raw.get('total_duration'),
    'load_duration_ns': raw.get('load_duration'),
    'prompt_eval_count': raw.get('prompt_eval_count'),
    'eval_count': raw.get('eval_count'),
    'think_requested': False,
    'thinking_field_present': bool(raw.get('message', {}).get('thinking')),
    'temperature': 0,
    'seed': 42,
    'num_predict': 4096,
    'source_path': str(SCENE_PATH),
    'source_sha256': SOURCE_SHA256,
}
(ROOT / 'run-metadata.json').write_text(json.dumps(metadata, indent=2) + '\n')
print(json.dumps(metadata, indent=2))
