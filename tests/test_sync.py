import contextlib
import io
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import sync
from build import find_tool


class SyncTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix='thesis test ')
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        (self.root / 'bab').mkdir()
        (self.root / 'bab/bab1.tex').write_text('Original text', encoding='utf8')
        self.proposal = self.root / 'staging/session/proposal'
        (self.proposal / 'bab').mkdir(parents=True)
        (self.proposal / 'bab/bab1.tex').write_text('Revised text', encoding='utf8')
        self.output = contextlib.redirect_stdout(io.StringIO())
        self.output.__enter__()
        self.addCleanup(self.output.__exit__, None, None, None)

    def plan(self):
        return sync.make_plan(self.proposal, self.root)

    def test_apply_and_rollback_restore_original_and_remove_new_asset(self):
        (self.proposal / 'gambar').mkdir()
        (self.proposal / 'gambar/example.png').write_bytes(b'asset')
        plan = self.plan()
        sync.transition(plan, root=self.root)
        self.assertEqual((self.root / 'bab/bab1.tex').read_text(), 'Revised text')
        self.assertTrue((self.root / 'gambar/example.png').exists())
        sync.transition(plan, rollback=True, root=self.root)
        self.assertEqual((self.root / 'bab/bab1.tex').read_text(), 'Original text')
        self.assertFalse((self.root / 'gambar/example.png').exists())

    def test_conflict_prevents_all_writes(self):
        (self.proposal / 'bab/bab2.tex').write_text('New chapter')
        plan = self.plan()
        (self.root / 'bab/bab1.tex').write_text('Manual revision')
        with self.assertRaisesRegex(ValueError, 'Konflik'):
            sync.transition(plan, root=self.root)
        self.assertFalse((self.root / 'bab/bab2.tex').exists())
        self.assertEqual((self.root / 'bab/bab1.tex').read_text(), 'Manual revision')

    def test_rollback_rejects_newer_manual_revision(self):
        plan = self.plan()
        sync.transition(plan, root=self.root)
        (self.root / 'bab/bab1.tex').write_text('Newer manual text')
        with self.assertRaisesRegex(ValueError, 'Konflik'):
            sync.transition(plan, rollback=True, root=self.root)
        self.assertEqual((self.root / 'bab/bab1.tex').read_text(), 'Newer manual text')

    def test_format_is_protected(self):
        (self.proposal / 'format').mkdir()
        (self.proposal / 'format/upnvj.tex').write_text('bad')
        with self.assertRaisesRegex(ValueError, 'isi naskah'):
            self.plan()

    def test_project_opened_through_linked_folder(self):
        link = self.root.with_name(self.root.name + ' link')
        if sys.platform == 'win32':
            import _winapi
            _winapi.CreateJunction(str(self.root), str(link))
            self.addCleanup(link.rmdir)
        else:
            link.symlink_to(self.root, target_is_directory=True)
            self.addCleanup(link.unlink)
        plan = sync.make_plan(link / 'staging/session/proposal', link)
        sync.transition(plan, root=link)
        self.assertEqual((self.root / 'bab/bab1.tex').read_text(), 'Revised text')

    def test_symbol_list_is_content(self):
        self.assertTrue(sync.allowed('src/simbol.tex'))
        self.assertFalse(sync.allowed('src/sampul.tex'))

    def test_tampered_snapshot_is_rejected(self):
        plan = self.plan()
        (self.root / '.sync/plans' / plan / 'after/bab/bab1.tex').write_text('tampered')
        with self.assertRaisesRegex(ValueError, 'Snapshot'):
            sync.transition(plan, root=self.root)

    def test_traversal_and_absolute_paths_are_rejected(self):
        for path in ('../outside', '/outside', 'bab/../../outside', 'bab\\..\\outside'):
            with self.subTest(path=path), self.assertRaises(ValueError):
                sync.safe_path(self.root, path)

    def test_empty_proposal_does_not_change_active_text(self):
        (self.proposal / 'bab/bab1.tex').write_text('Original text')
        with self.assertRaisesRegex(ValueError, 'Tidak ada perubahan'):
            self.plan()

    def test_status_write_failure_restores_content(self):
        plan = self.plan()
        with patch.object(sync, 'write_json', side_effect=OSError('disk full')):
            with self.assertRaises(OSError):
                sync.transition(plan, root=self.root)
        self.assertEqual((self.root / 'bab/bab1.tex').read_text(), 'Original text')
        manifest = json.loads((self.root / '.sync/plans' / plan / 'manifest.json').read_text())
        self.assertEqual(manifest['state'], 'planned')

    def test_rollback_status_failure_restores_applied_version(self):
        plan = self.plan()
        sync.transition(plan, root=self.root)
        with patch.object(sync, 'write_json', side_effect=OSError('disk full')):
            with self.assertRaises(OSError):
                sync.transition(plan, rollback=True, root=self.root)
        self.assertEqual((self.root / 'bab/bab1.tex').read_text(), 'Revised text')
        manifest = json.loads((self.root / '.sync/plans' / plan / 'manifest.json').read_text())
        self.assertEqual(manifest['state'], 'applied')

    def test_symlinked_snapshot_folder_is_rejected_before_write(self):
        outside = self.root / 'outside'
        outside.mkdir()
        try:
            (self.root / '.sync').symlink_to(outside, target_is_directory=True)
        except OSError:
            self.skipTest('Symlink privilege not available')
        with self.assertRaisesRegex(ValueError, 'Symlink'):
            self.plan()
        self.assertFalse(list(outside.iterdir()))

    def test_pdf_rejected_with_clear_message(self):
        source = self.root / 'draft.pdf'
        source.write_bytes(b'pdf')
        with self.assertRaisesRegex(ValueError, 'PDF/scan'):
            sync.import_draft(source, self.root)

    @unittest.skipUnless(find_tool('pandoc'), 'Pandoc not installed')
    def test_markdown_and_docx_import_preserve_unicode_and_embedded_image(self):
        import base64
        source = self.root / 'draft awal.md'
        source.write_text('# BAB I Pendahuluan\n\nIsi peneliti: café dan naïve.\n\n## Latar Belakang\n\nTeks *italic*.\n\n![Gambar](my%20image.png)\n', encoding='utf8')
        (self.root / 'my image.png').write_bytes(base64.b64decode('iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mP8/x8AAwMCAO+aN1sAAAAASUVORK5CYII='))
        docx = self.root / 'draft awal.docx'
        subprocess.run([find_tool('pandoc'), str(source), '--resource-path', str(self.root), '-o', str(docx)], check=True)
        for path in (source, docx):
            with self.subTest(format=path.suffix):
                initial_hash = sync.file_hash(path)
                result = sync.import_draft(path, self.root)
                manifest = json.loads((result / 'manifest.json').read_text(encoding='utf8'))
                self.assertEqual(manifest['source_sha256'], initial_hash)
                self.assertEqual(sync.file_hash(path), initial_hash)
                self.assertIn('café', (result / 'draft.tex').read_text(encoding='utf8'))
                self.assertEqual(manifest['inventory']['Image'], 1)
                self.assertTrue(list((result / 'media').rglob('*.png')))
                self.assertEqual((self.root / 'bab/bab1.tex').read_text(), 'Original text')

    @unittest.skipUnless(find_tool('pandoc'), 'Pandoc not installed')
    def test_remote_image_is_rejected_before_extraction(self):
        source = self.root / 'remote.md'
        source.write_text('![remote](https://example.com/private.png)')
        with self.assertRaisesRegex(ValueError, 'eksternal'):
            sync.import_draft(source, self.root)

    @unittest.skipUnless(find_tool('pandoc'), 'Pandoc not installed')
    def test_encoded_image_traversal_is_rejected(self):
        source = self.root / 'traversal.md'
        source.write_text('![outside](%2e%2e/outside.png)')
        with self.assertRaisesRegex(ValueError, 'Path tidak diperbolehkan'):
            sync.import_draft(source, self.root)


if __name__ == '__main__':
    unittest.main()
