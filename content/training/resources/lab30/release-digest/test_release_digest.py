import json,tempfile,unittest
from pathlib import Path
from release_digest import select_releases,render_report,save_report,wrong_filter_first

def row(id='R1',state='published',version='1.0',source='doc-A'):
    return dict(id=id,state=state,version=version,source=source)

class Acceptance(unittest.TestCase):
    def test_published(self):self.assertEqual(select_releases([row()]),[row()])
    def test_draft(self):self.assertEqual(select_releases([row(state='draft')]),[])
    def test_last_wins(self):self.assertEqual(select_releases([row(),row(version='1.1')]),[row(version='1.1')])
    def test_last_draft_removes(self):self.assertEqual(select_releases([row(),row(state='draft')]),[])
    def test_input_order_matters_for_duplicate(self):self.assertEqual(select_releases([row(state='draft'),row()]),[row()])
    def test_sort_ids(self):self.assertEqual([x['id'] for x in select_releases([row('R3'),row('R1')])],['R1','R3'])
    def test_empty(self):self.assertEqual(render_report([]),'# Rapport de versions\n\nAucune version publiée.\n')
    def test_invalid_is_rejected(self):
        with self.assertRaises(ValueError):select_releases([row(state='hidden')])
    def test_missing_source(self):
        r=row();del r['source']
        with self.assertRaises(ValueError):select_releases([r])
    def test_wrong_document_type(self):
        with self.assertRaises(ValueError):select_releases({'id':'R1'})
    def test_inputs_unmodified(self):
        rows=[row(),row(version='1.1')];before=json.dumps(rows,sort_keys=True);select_releases(rows);self.assertEqual(json.dumps(rows,sort_keys=True),before)
    def test_repeated_render_is_same(self):self.assertEqual(render_report([row()]),render_report([row()]))
    def test_invalid_preserves_existing_file(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'report.md';p.write_text('Ancien rapport')
            with self.assertRaises(ValueError):save_report([row(state='bad')],p)
            self.assertEqual(p.read_text(),'Ancien rapport');self.assertFalse(p.with_name('report.md.pending').exists())
    def test_filter_first_keeps_withdrawn_release(self):
        rows=[row(),row(state='draft'),row('R2')]
        good=select_releases(rows);bad=wrong_filter_first(rows)
        self.assertEqual([x['id'] for x in good],['R2']);self.assertEqual([x['id'] for x in bad],['R1','R2'])

if __name__=='__main__':unittest.main(verbosity=2)
