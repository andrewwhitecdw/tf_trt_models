import os
import unittest


class TestClassificationQuality(unittest.TestCase):
    def _read_source(self):
        path = os.path.join(os.path.dirname(__file__), '..', 'tf_trt_models', 'classification.py')
        with open(path, 'r') as f:
            return f.read()

    def test_no_unused_tarfile_import(self):
        source = self._read_source()
        self.assertNotIn('import tarfile', source)

    def test_no_dead_checkpoint_assignment(self):
        source = self._read_source()
        self.assertNotIn("checkpoint_path = ''", source)

    def test_no_unnecessary_global_statements(self):
        source = self._read_source()
        self.assertNotIn('    global NETS, input_name, output_name', source)

    def test_uses_check_call_for_subprocess(self):
        source = self._read_source()
        self.assertNotIn('subprocess.call', source)
        self.assertIn('subprocess.check_call', source)
