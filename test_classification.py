import unittest

from tf_trt_models.classification import download_classification_checkpoint


class TestDownloadClassificationCheckpoint(unittest.TestCase):
    def test_unknown_model_raises_value_error(self):
        with self.assertRaises(ValueError):
            download_classification_checkpoint('not_a_supported_model')


if __name__ == '__main__':
