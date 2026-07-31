import os
import shutil
import sys
import tempfile
import types
import unittest
from unittest import mock


# Minimal stubs so build_detection_graph can be exercised without a full TF/OD install.
class FakeNode:
    def __init__(self, name, op=''):
        self.name = name
        self.op = op
        self.input = []
        self.device = ''


class FakeGraphDef:
    def __init__(self):
        self.node = []

    def ParseFromString(self, data):
        self.node = [FakeNode('detection_masks'), FakeNode('detection_boxes')]
        return self


class FakeGraph:
    def __enter__(self):
        return self

    def __exit__(self, *args):
        return False

    def as_default(self):
        return self

    def as_graph_def(self):
        gd = FakeGraphDef()
        gd.node.append(FakeNode('const6', op='Const'))
        return gd


tf_mock = mock.MagicMock()
tf_mock.GraphDef = FakeGraphDef
tf_mock.Graph.return_value = FakeGraph()
tf_mock.Session.return_value.__enter__ = mock.Mock(return_value=tf_mock.Session.return_value)
tf_mock.Session.return_value.__exit__ = mock.Mock(return_value=False)
sys.modules['tensorflow'] = tf_mock

od = types.ModuleType('object_detection')
sys.modules['object_detection'] = od
od_protos = types.ModuleType('object_detection.protos')
sys.modules['object_detection.protos'] = od_protos
pipeline_pb2 = types.ModuleType('pipeline_pb2')


class FakeModel:
    def HasField(self, name):
        return False


class FakeConfig:
    model = FakeModel()


pipeline_pb2.TrainEvalPipelineConfig = lambda: FakeConfig()
sys.modules['object_detection.protos.pipeline_pb2'] = pipeline_pb2
sys.modules['object_detection.protos.image_resizer_pb2'] = types.ModuleType('image_resizer_pb2')
exporter = types.ModuleType('exporter')
sys.modules['object_detection.exporter'] = exporter

text_format = types.ModuleType('text_format')
text_format.Merge = lambda text, target, **kwargs: None
sys.modules['google'] = types.ModuleType('google')
sys.modules['google.protobuf'] = types.ModuleType('google.protobuf')
