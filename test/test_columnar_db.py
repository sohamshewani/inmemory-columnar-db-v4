```python
import unittest
from columnar_db import storage_init, storage_destroy, storage_ingest_data, storage_get_column

class TestColumnarDB(unittest.TestCase):
    def setUp(self):
        self.storage = storage_init()

    def tearDown(self):
        storage_destroy(self.storage)

    def test_storage_ingest_data(self):
        data1 = {
            'name': 'column1',
            'data': [1, 2, 3],
            'size': 3
        }
        data2 = {
            'name': 'column2',
            'data': [4, 5, 6],
            'size': 3
        }
        storage_ingest_data(self.storage, data1)
        storage_ingest_data(self.storage, data2)
        self.assertEqual(len(self.storage.columns), 2)
        self.assertEqual(self.storage.columns[0].name, 'column1')
        self.assertEqual(self.storage.columns[1].name, 'column2')

    def test_storage_get_column(self):
        data1 = {
            'name': 'column1',
            'data': [1, 2, 3],
            'size': 3
        }
        storage_ingest_data(self.storage, data1)
        column = storage_get_column(self.storage, 'column1')
        self.assertEqual(column.name, 'column1')
        self.assertEqual(column.size, 3)

if __name__ == '__main__':
    unittest.main()
```
