import unittest, core
class T(unittest.TestCase):
    def test_ok(self):
        self.assertEqual(core.flag_pii_columns(['id', 'user_email', 'total']), ['user_email'])
if __name__=='__main__': unittest.main()
