import os
import unittest


class TestGraphUtilsQuality(unittest.TestCase):
    def _read_source(self):
        path = os.path.join(os.path.dirname(__file__), '..', 'tf_trt_models', 'graph_utils.py')
        with open(path, 'r') as f:
            return f.read()

    def test_no_dead_commented_code(self):
        source = self._read_source()
        self.assertNotIn(
            "#tf_y = tf.nn.relu(tf.subtract(tf_6, tf.nn.relu(tf_x, name='relu1'), name='sub'), name='relu2')",
            source)
        self.assertNotIn(
            "#tf_y = tf.subtract(tf_6, tf_y, name=output_name)",
            source)
