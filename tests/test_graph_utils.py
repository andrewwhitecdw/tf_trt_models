import unittest

import tensorflow as tf

from tf_trt_models.graph_utils import convert_relu6, make_relu6


class TestGraphUtils(unittest.TestCase):
    def test_make_relu6_removes_unused_nodes(self):
        graph_def = make_relu6('my_output', 'my_input')
        names = [node.name for node in graph_def.node]
        self.assertNotIn('my_input', names)
        self.assertNotIn('const6', names)
        self.assertIn('my_output', names)

    def test_convert_relu6_replaces_all_relu6_nodes(self):
        graph = tf.Graph()
        with graph.as_default():
            x = tf.placeholder(tf.float32, [None, 10], name='x')
            a = tf.nn.relu6(x, name='relu6_a')
            b = tf.nn.relu6(a, name='relu6_b')
        graph_def = convert_relu6(graph.as_graph_def())
        ops = [node.op for node in graph_def.node]
        self.assertNotIn('Relu6', ops)
        self.assertEqual(ops.count('Relu'), 4)
