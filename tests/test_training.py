"""Publication boundary, portable files and additive prerequisite routes."""
import copy
import hashlib
import json
import tempfile
import unittest
from datetime import date
from pathlib import Path

import training


class TrainingChecks(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        reviews = {k: {'status': 'approved', 'date': '2026-12-04'}
                   for k in ('technical', 'rights_privacy', 'publication', 'narration')}
        self.data = {'schema': 1, 'files': {}, 'lessons': []}
        for number, parents in [(101, []), (201, [101]), (301, [201])]:
            for name, body in [('index.html', '<figure data-learning-visual="example"><figcaption>Une demande atteint un service.</figcaption></figure>'),
                               ('texte.md', '# Exemple\n\nUne demande atteint un service.')]:
                path = f'courses/{number}/{name}'
                target = self.root / path
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_text(body)
                self.data['files'][path] = hashlib.sha256(target.read_bytes()).hexdigest()
            path = f'courses/{number}/audio/01.mp3'
            target = self.root / path
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(b'ID3-unit-fixture-not-a-real-course')
            self.data['files'][path] = hashlib.sha256(target.read_bytes()).hexdigest()
            self.data['lessons'].append({'number': number, 'title': f'Formation {number}',
                'objective': 'Suivre une demande.', 'revision': 'test-1',
                'source_date': '2026-12-04', 'reader': f'courses/{number}/index.html',
                'transcript': f'courses/{number}/texte.md', 'seconds': 1201,
                'prerequisites': parents, 'has_audio': True, 'reviews': copy.deepcopy(reviews)})

    def tearDown(self):
        self.tmp.cleanup()

    def load(self, preview=False):
        (self.root / 'catalogue.json').write_text(json.dumps(self.data))
        return training.load(self.root, preview=preview)

    def test_public_refuses_unapproved_narration_and_preview_allows_it(self):
        self.data['lessons'][0]['reviews']['narration']['status'] = 'pending'
        with self.assertRaisesRegex(ValueError, 'narration publication approval'):
            self.load()
        self.assertEqual(len(self.load(preview=True)['lessons']), 3)

    def test_each_course_needs_publication_review(self):
        self.data['lessons'][1]['reviews']['publication']['status'] = 'pending'
        with self.assertRaisesRegex(ValueError, 'publication approval'):
            self.load()

    def test_audio_cannot_bypass_review_by_false_metadata(self):
        self.data['lessons'][0]['has_audio'] = False
        self.data['lessons'][0]['reviews'].pop('narration')
        with self.assertRaisesRegex(ValueError, 'media declaration'):
            self.load()

    def test_cycle_unknown_prerequisite_and_duplicate_refused(self):
        self.data['lessons'][0]['prerequisites'] = [301]
        with self.assertRaisesRegex(ValueError, 'cycle'):
            self.load()
        self.data['lessons'][0]['prerequisites'] = [999]
        with self.assertRaisesRegex(ValueError, 'unknown prerequisite'):
            self.load()
        self.data['lessons'][0]['prerequisites'] = []
        self.data['lessons'].append(copy.deepcopy(self.data['lessons'][0]))
        with self.assertRaisesRegex(ValueError, 'Duplicate'):
            self.load()

    def test_private_url_is_not_made_public_by_approval_metadata(self):
        path = self.root / 'courses/201/texte.md'
        path.write_text('Source: https://tenant.sharepoint.com/private')
        self.data['files']['courses/201/texte.md'] = hashlib.sha256(path.read_bytes()).hexdigest()
        with self.assertRaisesRegex(ValueError, 'Private/local reference'):
            self.load()

    def test_only_named_toy_server_files_may_document_loopback(self):
        path='resources/lab30/release-app/README.md'
        target=self.root/path
        target.parent.mkdir(parents=True,exist_ok=True)
        target.write_text('Teaching demo: open http://127.0.0.1:8790/ on your own machine.')
        self.data['files'][path]=hashlib.sha256(target.read_bytes()).hexdigest()
        with self.assertRaisesRegex(ValueError,'Private/local reference'):
            self.load()
        self.data['loopback_example_files']=[path]
        self.load()
        target.write_text('Private running app: http://127.0.0.1:8790/artifacts/private')
        self.data['files'][path]=hashlib.sha256(target.read_bytes()).hexdigest()
        with self.assertRaisesRegex(ValueError,'Private/local reference'):
            self.load()

    def test_a_course_cannot_request_its_own_loopback_exception(self):
        self.data['loopback_example_files']=['courses/201/index.html']
        with self.assertRaisesRegex(ValueError,'Unreviewed loopback'):
            self.load()

    def test_traversal_symlink_and_changed_asset_refused(self):
        for path in ('../outside.md', '/tmp/outside.md', 'https://example.org/file', 'courses/201/texte.md?q=1'):
            with self.assertRaises(ValueError):
                training.local_file(self.root, path)
        link = self.root / 'alias'
        link.symlink_to(self.root / 'courses', target_is_directory=True)
        with self.assertRaisesRegex(ValueError, 'symlink'):
            training.local_file(self.root, 'alias/201/texte.md')
        (self.root / 'courses/201/texte.md').write_text('Changed after review')
        with self.assertRaisesRegex(ValueError, 'hash mismatch'):
            self.load()

    def test_explicit_files_only_and_relative_map_routes(self):
        (self.root / 'private-unlisted.txt').write_text('Not a publication file')
        data = self.load()
        out = self.root / 'output'

        def write(path, content):
            target = out / path
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(content)

        training.build(data, out, lambda title, body, *a, **k: body, write, date(2026, 12, 4))
        self.assertFalse((out / 'formations/private-unlisted.txt').exists())
        index = (out / 'formations/index.html').read_text()
        self.assertIn('courses/301/index.html', index)
        self.assertNotIn('autoplay', index)
        self.assertIn('20:01', index)
        graph = (out / 'formations/carte/index.html').read_text()
        self.assertIn('"prerequisites": [201]', graph)
        self.assertIn('../courses/101/index.html', graph)
        self.assertIn('data-learning-visual', graph)
        self.assertNotIn('file://', graph)

    def test_training_review_deadline_does_not_reset_publication(self):
        lessons=copy.deepcopy(self.data['lessons'])
        for lesson in lessons:lesson['published']='2026-12-04'
        rows=training.review_rows(lessons,date(2027,3,4))
        self.assertTrue(all(x['due']=='2027-03-04' for x in rows))
        self.assertTrue(all(x['status']=='À relire' for x in rows))
        self.assertTrue(all(x['published']=='2026-12-04' for x in rows))


if __name__ == '__main__':
    unittest.main()
