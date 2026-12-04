"""Optional static training pathway. Private previews never enter a public build.

Only explicitly listed, hash-checked files are copied. The source bundle can stay
outside this repository until its content and media receive publication approval.
"""
import hashlib
import calendar
import json
import shutil
from datetime import date
from html import escape
from pathlib import Path
from urllib.parse import urlsplit

LEVELS = {100: ('Les bases', 'Suivre une demande, comprendre le modèle et utiliser un agent.'),
          200: ('Ouvrir les mécanismes', 'Relier calcul, mémoire, moteurs et mesures.'),
          300: ('Construire et tester', 'Appliquer les mécanismes à un service et à un projet.'),
          400: ('Veille technologique', 'Comprendre ce que les nouvelles techniques changent.'),
          500: ('Lire le marché', 'Comparer les acteurs, les offres et les capacités disponibles.'),
          600: ('Choisir une stratégie', 'Décider avec les coûts, les dépendances et les risques.')}
PRIVATE = ('sharepoint.com', 'teams.microsoft.com', '/users/', 'file://')
LOOPBACK = ('127.0.0.1', 'localhost')


def esc(value):
    return escape(str(value), quote=True)


def local_file(root, relative):
    """Reject absolute URLs, traversal and symlinks, including symlinked parents."""
    url = urlsplit(relative)
    p = Path(relative)
    if url.scheme or url.netloc or url.query or url.fragment or p.is_absolute() or '..' in p.parts:
        raise ValueError('Training paths must be relative bundle files')
    target = root / p
    if any((root / Path(*p.parts[:i])).is_symlink() for i in range(1, len(p.parts) + 1)):
        raise ValueError('Training symlinks are refused')
    if not target.is_file() or not target.resolve().is_relative_to(root.resolve()):
        raise ValueError('Missing training file: ' + relative)
    return target


def load(root, preview=False):
    root = Path(root)
    manifest = root / 'catalogue.json'
    if not manifest.is_file():
        return None
    data = json.loads(manifest.read_text())
    if data.get('schema') != 1 or not data.get('lessons'):
        raise ValueError('Invalid training catalogue')
    lessons = data['lessons']
    numbers = [x['number'] for x in lessons]
    if len(numbers) != len(set(numbers)):
        raise ValueError('Duplicate training number')
    files = data.get('files', {})
    # A reviewed exercise may intentionally start its own loopback-only server.
    # This never permits links into a private running application.
    examples = set(data.get('loopback_example_files', []))
    allowed_example_paths = {
        'resources/lab30/README.md',
        'resources/lab30/release-app/README.md',
        'resources/lab30/release-app/server.py',
        'resources/lab30/release-app/check_app.py',
    }
    if not examples.issubset(allowed_example_paths) or not examples.issubset(files):
        raise ValueError('Unreviewed loopback exercise exception')
    total = 0
    for relative, expected in files.items():
        target = local_file(root, relative)
        if hashlib.sha256(target.read_bytes()).hexdigest() != expected:
            raise ValueError('Training file hash mismatch: ' + relative)
        total += target.stat().st_size
        if not preview and target.suffix in ('.html', '.md', '.json', '.txt', '.py'):
            text = target.read_text().lower()
            if any(token in text for token in PRIVATE):
                raise ValueError('Private/local reference in training file: ' + relative)
            if any(token in text for token in LOOPBACK):
                if relative not in examples or '/artifacts/' in text or ':5476' in text or ':22487' in text:
                    raise ValueError('Private/local reference in training file: ' + relative)
    if total > 950_000_000:
        raise ValueError('Training bundle leaves too little room for the Pages site')
    for lesson in lessons:
        n = lesson['number']
        if not isinstance(n, int) or n // 100 * 100 not in LEVELS:
            raise ValueError('Unknown training level')
        for field in ('title', 'objective', 'revision', 'source_date', 'reader', 'transcript'):
            if not lesson.get(field):
                raise ValueError(f'Training {n} needs {field}')
        date.fromisoformat(lesson['source_date'])
        for field in ('reader', 'transcript'):
            if lesson[field] not in files:
                raise ValueError(f'Training {n}: undeclared {field}')
        for parent in lesson.get('prerequisites', []):
            if parent not in numbers or parent == n:
                raise ValueError(f'Training {n}: unknown prerequisite')
        if not 0 < lesson['seconds'] <= 7200:
            raise ValueError('Invalid training duration')
        media_prefix = str(Path(lesson['reader']).parent) + '/'
        has_media = any(path.startswith(media_prefix) and Path(path).suffix.lower() in
                        ('.mp3', '.wav', '.ogg', '.m4a', '.mp4', '.webm') for path in files)
        if bool(lesson.get('has_audio')) != has_media:
            raise ValueError(f'Training {n}: media declaration does not match bundle files')
        if not preview:
            reviews = lesson.get('reviews', {})
            for kind in ('technical', 'rights_privacy', 'publication'):
                review = reviews.get(kind, {})
                if review.get('status') != 'approved':
                    raise ValueError(f'Training {n}: {kind} approval required')
                date.fromisoformat(review['date'])
            if lesson.get('has_audio') and reviews.get('narration', {}).get('status') != 'approved':
                raise ValueError(f'Training {n}: narration publication approval required')
    if not preview:
        metadata = json.dumps(lessons, ensure_ascii=False).lower()
        if any(token in metadata for token in PRIVATE + LOOPBACK):
            raise ValueError('Private/local training metadata')
    by_id = {x['number']: x for x in lessons}
    visiting, seen = set(), set()

    def visit(n):
        if n in visiting:
            raise ValueError('Training prerequisite cycle')
        if n in seen:
            return
        visiting.add(n)
        for parent in by_id[n].get('prerequisites', []):
            visit(parent)
        visiting.remove(n)
        seen.add(n)

    for n in numbers:
        visit(n)
    return dict(data, _root=root, _bytes=total)


def home_block(data):
    if not data:
        return ''
    count = len(data['lessons'])
    return (f'<section class="training-home" aria-labelledby="training-home-title">'
            '<div><span class="eyebrow">DO TANK 2027 · FORMATIONS EN FRANÇAIS</span>'
            '<h2 id="training-home-title">Comprendre, puis mettre en pratique</h2>'
            f'<p>{count} formations reliées par leurs prérequis. Des schémas que vous pouvez '
            'faire avancer, le texte à lire et une narration à lancer quand vous le souhaitez.</p>'
            '<a class="training-primary" href="formations/index.html">Ouvrir le parcours</a> '
            '<a href="formations/carte/index.html">Voir la carte</a></div>'
            '<figure data-learning-visual="training-path"><ol class="training-mini-path">'
            '<li>Comprendre</li><li>Construire</li><li>Comparer</li><li>Décider</li></ol>'
            '<figcaption>Les niveaux supérieurs utilisent les bases et ajoutent de nouvelles questions.</figcaption>'
            '</figure></section>')


def fmt(seconds):
    value = round(seconds)
    return f'{value // 60}:{value % 60:02d}'


def review_rows(lessons, today):
    rows=[]
    for lesson in lessons:
        reviewed=lesson['reviews']['technical']['date']
        d=date.fromisoformat(reviewed)
        month=d.year*12+d.month-1+3
        year,month=divmod(month,12)
        due=date(year,month+1,min(d.day,calendar.monthrange(year,month+1)[1]))
        rows.append({'slug':f'formation-{lesson["number"]}', 'title':f'{lesson["number"]} — {lesson["title"]}',
            'content_type':'formation','published':lesson.get('published'),'last_reviewed':reviewed,'tested':None,
            'action':'Relire la formation','due':str(due),'status':'À relire' if today>=due else 'À jour',
            'path':'../formations/'+lesson['reader']})
    return rows


def dependencies(lesson, lookup, prefix=''):
    return ' · '.join(f'<a href="{prefix}{esc(lookup[n]["reader"])}">{n}</a>'
                      for n in lesson.get('prerequisites', [])) or 'Aucun'


def build(data, out, shell, write, today, preview=False):
    if not data:
        return
    destination = out / 'formations'
    root = data['_root']
    for relative in data['files']:
        target = destination / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(local_file(root, relative), target)
    lessons = sorted(data['lessons'], key=lambda x: x['number'])
    lookup = {x['number']: x for x in lessons}
    cards = []
    for x in lessons:
        level = x['number'] // 100 * 100
        cards.append(f'<article class="training-card" id="formation-{x["number"]}" data-level="{level}">'
                     f'<span class="eyebrow">FORMATION {x["number"]} · {fmt(x["seconds"])} · 1×</span>'
                     f'<h3><a href="{esc(x["reader"])}">{esc(x["title"])}</a></h3>'
                     f'<p>{esc(x["objective"])}</p>'
                     f'<p class="training-prerequisites">À connaître avant : {dependencies(x, lookup)}.</p>'
                     f'<p class="training-dates">Repères et sources : {esc(x["source_date"])}.</p>'
                     f'<a href="{esc(x["transcript"])}" download>Texte et sources · Markdown</a></article>')
    filters = ''.join(f'<option value="{n}">{n // 100}0x — {esc(v[0])}</option>' for n, v in LEVELS.items())
    visual = ('<figure class="training-overview" data-learning-visual="training-levels">'
              '<ol class="training-mini-path">' + ''.join(
                  f'<li><strong>{n // 100}0x</strong><span>{esc(v[0])}</span></li>' for n, v in LEVELS.items()) + '</ol>'
              '<figcaption>Les prérequis indiquent le chemin utile. Vous pouvez rejoindre un niveau directement '
              'si vous maîtrisez déjà les formations dont il dépend.</figcaption></figure>')
    body = ('<p class="breadcrumb"><a href="../index.html">La bibliothèque</a> › Formations</p>'
            '<div class="eyebrow">DO TANK 2027 · INGÉNIEURS ET DÉVELOPPEURS</div>'
            '<h1>Un parcours pour comprendre et utiliser l’IA</h1>'
            '<p class="intro">Partez des bases, ouvrez les mécanismes, puis construisez un service. '
            'La veille, le marché et la stratégie s’appuient sur ce trajet.</p>' + visual +
            '<p><a href="carte/index.html">Choisir un chemin sur la carte des prérequis</a></p>'
            '<p>La narration démarre uniquement à votre demande. Les schémas suivent la voix ; '
            'vous pouvez aussi les parcourir vous-même. Vos notes restent dans ce navigateur. '
            'Pour les reprendre depuis une ancienne copie, exportez puis importez votre progression dans le lecteur.</p>'
            '<div class="training-filters"><label>Rechercher une formation '
            '<input id="training-search" type="search" placeholder="KV cache, agents, marché…"></label>'
            '<label>Niveau <select id="training-level"><option value="all">Tous les niveaux</option>' + filters + '</select></label>'
            '<p id="training-count" aria-live="polite"></p></div>'
            '<div class="training-grid">' + ''.join(cards) + '</div>'
            '<p id="training-empty" hidden>Aucune formation ne correspond à cette recherche.</p>'
            '<script defer src="../assets/training.js"></script>')
    write('formations/index.html', shell('Do tank 2027 — formations', body, '../', sidebar=''))
    nodes = json.dumps([{'number': x['number'], 'title': x['title'],
                         'prerequisites': x.get('prerequisites', []), 'reader': '../' + x['reader']}
                        for x in lessons], ensure_ascii=False).replace('</', '<\\/')
    options = ''.join(f'<option value="{x["number"]}">{x["number"]} — {esc(x["title"])}</option>' for x in lessons)
    sections = []
    for level, (title, description) in LEVELS.items():
        rows = ''.join(f'<li data-map-number="{x["number"]}"><a href="../{esc(x["reader"])}">'
                       f'<strong>{x["number"]}</strong> {esc(x["title"])}</a>'
                       f'<small>Prérequis : {dependencies(x, lookup, "../")}</small></li>'
                       for x in lessons if x['number'] // 100 * 100 == level)
        if rows:
            sections.append(f'<section><h2>{level // 100}0x — {esc(title)}</h2><p>{esc(description)}</p><ul>{rows}</ul></section>')
    map_body = ('<p class="breadcrumb"><a href="../../index.html">La bibliothèque</a> › '
                '<a href="../index.html">Formations</a> › Carte</p><h1>Par où commencer ?</h1>'
                '<p class="intro">Choisissez votre objectif. La carte souligne les formations qui le préparent, '
                'dans l’ordre des prérequis. Les autres restent accessibles.</p>'
                '<label>La formation que je veux suivre <select id="training-target">' + options + '</select></label>'
                '<figure data-learning-visual="prerequisite-map" class="training-map">'
                '<div id="training-route" aria-live="polite"></div>'
                '<figcaption>Ce chemin contient les prérequis directs et indirects de votre objectif. '
                'Une formation n’est affichée qu’une fois.</figcaption></figure>'
                '<div class="training-levels">' + ''.join(sections) + '</div>'
                '<script id="training-nodes" type="application/json">' + nodes + '</script>'
                '<script defer src="../../assets/training.js"></script>')
    write('formations/carte/index.html', shell('La carte des formations', map_body, '../../', sidebar=''))
    # This is public navigation metadata only; review/identity records remain in the source catalogue.
    write('formations/catalogue.json', json.dumps({'as_of': str(today), 'lessons': [
        {k: x[k] for k in ('number', 'title', 'objective', 'reader', 'prerequisites', 'seconds', 'source_date')}
        for x in lessons]}, ensure_ascii=False, indent=2) + '\n')
    ledger_file=out/'maintenance/ledger.json'
    if not preview and ledger_file.is_file():
        ledger=json.loads(ledger_file.read_text())
        ledger['items'].extend(review_rows(lessons,today))
        write('maintenance/ledger.json',json.dumps(ledger,ensure_ascii=False,indent=2)+'\n')
        rows=''.join(f'<li><a href="{esc(x["path"])}">{esc(x["title"])}</a><p>{esc(x["action"])} · '
                     f'<time datetime="{x["due"]}">{x["due"]}</time> · {esc(x["status"])}</p></li>'
                     for x in sorted(ledger['items'],key=lambda x:x['due'] or '9999'))
        page_file=out/'maintenance/index.html'
        page=page_file.read_text()
        marker='<ol class="review-queue">'
        a=page.index(marker)+len(marker);b=page.index('</ol>',a)
        write('maintenance/index.html',page[:a]+rows+page[b:])
    if sum(f.stat().st_size for f in out.rglob('*') if f.is_file()) > 1_000_000_000:
        raise ValueError('Generated site exceeds the GitHub Pages 1 GB limit')
