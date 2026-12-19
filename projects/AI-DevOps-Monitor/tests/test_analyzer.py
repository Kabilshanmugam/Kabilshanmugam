import unittest
from analyzer import analyze, summarize

class AnalyzerTests(unittest.TestCase):
    def test_disk_alert(self):
        data={'hostname':'test','filesystems':[{'mount':'/','used_percent':96}],
              'memory_used_percent':10,'load_1m':0.1,'cpu_count':2}
        result=analyze(data)
        self.assertEqual(len(result),1)
        self.assertEqual(result[0]['type'],'disk')
        self.assertIn('96%',summarize(data,result))

    def test_no_alert(self):
        data={'filesystems':[{'mount':'/','used_percent':25}],
              'memory_used_percent':20,'load_1m':0.1,'cpu_count':2}
        self.assertEqual(analyze(data),[])

    def test_memory_alert(self):
        data={'filesystems':[],'memory_used_percent':95,'load_1m':0.1,'cpu_count':2}
        self.assertEqual(analyze(data)[0]['type'],'memory')

    def test_load_alert(self):
        data={'filesystems':[],'memory_used_percent':30,'load_1m':4,'cpu_count':2}
        self.assertEqual(analyze(data)[0]['type'],'load')

    def test_missing_values(self):
        self.assertEqual(analyze({}),[])

if __name__ == '__main__':
    unittest.main()
