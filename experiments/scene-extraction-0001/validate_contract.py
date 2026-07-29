#!/usr/bin/env python3
import json
import re
import sys
from pathlib import Path

import jsonschema

ROOT = Path(__file__).resolve().parent
SCENE = Path('/mnt/data-drive/test vault/book 01/chapter 001/scene_01/scene_01.md')
CONTRACT = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / 'scene_01.contract.experimental.json'
REPORT = Path(sys.argv[2]) if len(sys.argv) > 2 else ROOT / 'validation-report.json'
SCHEMA = ROOT / 'scene-facts.schema.json'

source = SCENE.read_text()
contract = json.loads(CONTRACT.read_text())
schema = json.loads(SCHEMA.read_text())
errors = []

try:
    jsonschema.validate(contract, schema)
except jsonschema.ValidationError as exc:
    errors.append(f'schema: {exc.message}')


def evidence_values(value, path=''):
    if isinstance(value, dict):
        for key, child in value.items():
            child_path = f'{path}.{key}' if path else key
            if key == 'evidence_quote':
                yield child_path, child
            elif key == 'evidence_quotes':
                for index, quote in enumerate(child):
                    yield f'{child_path}[{index}]', quote
            else:
                yield from evidence_values(child, child_path)
    elif isinstance(value, list):
        for index, child in enumerate(value):
            yield from evidence_values(child, f'{path}[{index}]')

for path, quote in evidence_values(contract):
    if not quote:
        errors.append(f'{path}: evidence is empty')
    elif quote not in source:
        errors.append(f'{path}: not an exact contiguous source substring: {quote!r}')

for index, item in enumerate(contract['dialogue']):
    text = item['text']
    if not text:
        errors.append(f'dialogue[{index}].text: empty')
    elif text not in source:
        errors.append(f'dialogue[{index}].text: not an exact source substring: {text!r}')
    if '"' in text:
        errors.append(f'dialogue[{index}].text: includes quotation marks')

entity_names = {item['name'].casefold() for item in contract['entities']}
for required in ['kael', 'elian', 'elder', 'merchant']:
    if not any(required in name for name in entity_names):
        errors.append(f'fixture completeness: missing entity {required!r}')

location_names = {item['name'].casefold() for item in contract['locations']}
for forbidden in ["village elder's staff"]:
    if forbidden in location_names:
        errors.append(f'category error: object classified as location: {forbidden!r}')

for item in contract['locations']:
    if item['name'].casefold() == 'river' and item['presence'] == 'present':
        errors.append('presence error: river is referenced knowledge, not established as present')

for item in contract['objects']:
    if item['name'].casefold() == 'knife' and item['presence'] != 'present':
        errors.append('presence error: knife is physically present in Kael’s grip')

window = next((item for item in contract['entrances_exits'] if 'window' in item['name'].casefold()), None)
if not window:
    errors.append('fixture completeness: missing back-window exit')
elif set(window['used_by']) != {'Kael', 'Elian'}:
    errors.append('fixture correctness: back window must be used by Kael and Elian')

door = next((item for item in contract['entrances_exits'] if item['name'].casefold() == 'door'), None)
if door and door['used']:
    errors.append('fixture correctness: front door is referenced but not used in the scene')

if not contract['state']['ending_conditions']:
    errors.append('fixture completeness: ending_conditions is empty')

if contract['explicit_asset_references']:
    errors.append('asset-boundary error: source contains no literal asset references')

quoted_spans = re.findall(r'"([^"\n]+)"', source)
if len(contract['dialogue']) != len(quoted_spans):
    errors.append(
        f'dialogue completeness: source has {len(quoted_spans)} quoted spans; '
        f'candidate has {len(contract["dialogue"])} records'
    )

report = {
    'schema_valid': not any(e.startswith('schema:') for e in errors),
    'semantic_valid': not errors,
    'error_count': len(errors),
    'errors': errors,
    'source_quoted_spans': quoted_spans,
}
REPORT.write_text(json.dumps(report, indent=2, ensure_ascii=False) + '\n')
print(json.dumps(report, indent=2, ensure_ascii=False))
sys.exit(0 if not errors else 1)
