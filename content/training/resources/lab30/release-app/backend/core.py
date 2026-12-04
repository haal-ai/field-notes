"""Démonstration de formation : données inventées, aucun appel de modèle."""
import json
from pathlib import Path

def select_releases(records):
    if not isinstance(records,list):
        raise ValueError('Le document doit être une liste.')
    latest={}
    for row in records:
        if not isinstance(row,dict):
            raise ValueError('Chaque entrée doit être un objet.')
        for field in ('id','version','source','state'):
            if not isinstance(row.get(field),str) or not row[field].strip():
                raise ValueError('Champ texte requis : '+field)
        if row['state'] not in ('published','draft'):
            raise ValueError('État inconnu.')
        # Last occurrence, not latest semantic version or date.
        latest[row['id']]=dict(row)
    return [latest[key] for key in sorted(latest) if latest[key]['state']=='published']

def render_report(records):
    rows=select_releases(records)
    lines=['# Rapport de versions','']
    if not rows:lines.append('Aucune version publiée.')
    for row in rows:
        # Plain text lines for this controlled fixture, not arbitrary Markdown sanitization.
        lines.append(f"- {row['id']} | {row['version']} | {row['source']}")
    return '\n'.join(lines)+'\n'

def save_report(records,path):
    # Validate and render before replacing the output. This is not a full durable transaction.
    content=render_report(records)
    target=Path(path);temporary=target.with_name(target.name+'.pending')
    try:
        temporary.write_text(content,encoding='utf-8');temporary.replace(target)
    finally:
        temporary.unlink(missing_ok=True)
    return content

def wrong_filter_first(records):
    """Variant prepared for the course; all inputs already valid in its comparison."""
    latest={row['id']:row for row in records if row['state']=='published'}
    return [latest[key] for key in sorted(latest)]

if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser();p.add_argument('input',type=Path);p.add_argument('output',type=Path);a=p.parse_args()
    save_report(json.loads(a.input.read_text()),a.output)
