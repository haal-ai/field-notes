"""Pure training service shared by the standalone server and App Kit adapter."""
import hashlib,json
from pathlib import Path
from .core import render_report
class Conflict(ValueError):pass

def preview(payload):
    if not isinstance(payload,dict) or 'records' not in payload:raise ValueError('records requis.')
    report=render_report(payload['records'])
    canonical=json.dumps(payload['records'],sort_keys=True,ensure_ascii=False,separators=(',',':'))
    digest=hashlib.sha256(canonical.encode()).hexdigest()
    return dict(state='preview_ready',input_hash=digest,report=report,publication='none')

def create_draft(payload,data_dir):
    result=preview(payload)
    if payload.get('expected_hash')!=result['input_hash']:raise Conflict('Entrée modifiée : refaire la prévisualisation.')
    folder=Path(data_dir);folder.mkdir(parents=True,exist_ok=True)
    name='draft-'+result['input_hash'][:16]+'.md'
    target=folder/name;target.write_text(result['report'],encoding='utf-8')
    return dict(**{**result,'state':'draft_saved'},reference=name)
