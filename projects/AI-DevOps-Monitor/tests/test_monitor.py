import json
import unittest
from unittest.mock import patch
import monitor

class MonitorTests(unittest.TestCase):
    @patch('monitor.subprocess.run')
    def test_local_collect(self,runner):
        runner.return_value.stdout=json.dumps({'hostname':'local'})
        result=monitor.collect()
        self.assertEqual(result['hostname'],'local')
        self.assertEqual(runner.call_args.args[0][0],'bash')

    @patch('monitor.subprocess.run')
    def test_remote_uses_ssh(self,runner):
        runner.return_value.stdout=json.dumps({'hostname':'remote'})
        result=monitor.collect('192.168.1.20','ubuntu')
        self.assertEqual(result['hostname'],'remote')
        cmd=runner.call_args.args[0]
        self.assertEqual(cmd[0],'ssh')
        self.assertIn('StrictHostKeyChecking=yes',cmd)

    def test_requires_user(self):
        with self.assertRaises(ValueError):
            monitor.collect('example.local')

if __name__ == '__main__':
    unittest.main()
