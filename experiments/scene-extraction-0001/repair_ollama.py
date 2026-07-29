#!/usr/bin/env python3
import json
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SCENE_PATH = Path('/mnt/data-drive/test vault/book 01/chapter 001/scene_01/scene_01.md')
MODEL = 'qwen3.5:9b'

schema = json.loads((ROOT / 'scene-facts.schema.json').read_text())
prompt = (ROOT / 'prompt.md').read_text()
scene = SCENE_PATH.read_text()
prior = json.loads((ROOT / 'scene_01.contract.experimental.json').read_text())
report = json.loads((ROOT / 'validation-report.json').read_text())

repair_instruction = '''
The prior candidate passed JSON Schema but failed semantic validation. Produce a complete replacement, not a patch.

Mandatory repair rules:
- Resolve every supplied validator error against the source.
- Evidence fields must be non-empty exact contiguous source substrings. Never add leading/trailing ellipsis unless those dots literally occur at that position in the source.
- Extract every quoted dialogue span as its own record, with only the words inside quotation marks in `text`.
- Do not include quotation marks, speech attributions, or multiple disjoint quotations in one dialogue text.
- Include present, off-screen, and referenced named entities; do not turn objects into locations.
- Physical presence is current-scene presence, not general familiarity with a place.
- Be reasonably comprehensive for concrete present objects and major actions, but do not invent assets.
- The front door is mentioned but not used. Both Kael and Elian use the back window.
- Fill ending conditions from explicit ending prose.
- Keep `explicit_asset_references` empty because there are no literal asset links or paths.
'''

user_content = (
    repair_instruction
    + '\nVALIDATOR REPORT\n'
    + json.dumps(report, ensure_ascii=False)
    + '\nPRIOR CANDIDATE\n'
    + json.dumps(prior, ensure_ascii=False)
    + '\nSOURCE START\n'
    + scene
    + '\nSOURCE END'
)

payload = {
    'model': MODEL,
    'messages': [
        {'role': 'system', 'content': prompt},
        {'role': 'user', 'content': user_content},
    ],
    'stream': False,
    'think': False,
    'format': schema,
    'options': {
        'temperature': 0,
        'seed': 42,
        'num_ctx': 24576,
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
contract = json.loads(raw['message']['content'])

(ROOT / 'ollama-response.attempt-02.json').write_text(
    json.dumps(raw, indent=2, ensure_ascii=False) + '\n'
)
(ROOT / 'scene_01.contract.attempt-02.json').write_text(
    json.dumps(contract, indent=2, ensure_ascii=False) + '\n'
)
metadata = {
    'attempt': 2,
    'model': raw.get('model'),
    'done_reason': raw.get('done_reason'),
    'elapsed_wall_seconds': round(elapsed, 3),
    'prompt_eval_count': raw.get('prompt_eval_count'),
    'eval_count': raw.get('eval_count'),
    'think_requested': False,
    'thinking_field_present': bool(raw.get('message', {}).get('thinking')),
    'temperature': 0,
    'seed': 42,
    'repair_error_count': report['error_count'],
}
(ROOT / 'run-metadata.attempt-02.json').write_text(json.dumps(metadata, indent=2) + '\n')
print(json.dumps(metadata, indent=2))
