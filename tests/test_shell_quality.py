import os
import unittest


class TestShellQuality(unittest.TestCase):
    def _read_install_source(self):
        path = os.path.join(os.path.dirname(__file__), '..', 'install.sh')
        with open(path, 'r') as f:
            return f.read()

    def _read_protoc_source(self):
        path = os.path.join(os.path.dirname(__file__), '..', 'scripts', 'install_protoc.sh')
        with open(path, 'r') as f:
            return f.read()

    def test_install_has_error_handling(self):
        source = self._read_install_source()
        self.assertIn('set -e', source)

    def test_install_quotes_variables(self):
        source = self._read_install_source()
        self.assertNotIn('echo $PYTHON', source)
        self.assertIn('echo "$PYTHON"', source)

    def test_install_protoc_has_error_handling(self):
        source = self._read_protoc_source()
        self.assertIn('set -e', source)

    def test_install_protoc_quotes_variables(self):
        source = self._read_protoc_source()
        self.assertIn('PROTOC_DIR="data/protoc"', source)
