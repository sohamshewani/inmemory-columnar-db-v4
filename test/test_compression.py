```python
import unittest
from columnar_db import compression_init, compression_destroy, compression_compress

class TestCompression(unittest.TestCase):
    def setUp(self):
        self.compression = compression_init()

    def tearDown(self):
        compression_destroy(self.compression)

    def test_compression_compress(self):
        data1 = {
            'name': 'column1',
            'data': [1, 2, 3],
            'size': 3
        }
        compression_compress(self.compression, data1)
        # Add additional test cases

if __name__ == '__main__':
    unittest.main()
```
