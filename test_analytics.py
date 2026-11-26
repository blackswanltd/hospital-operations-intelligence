import unittest, sqlite3
from analytics import load,summary
class TestAnalytics(unittest.TestCase):
    def setUp(self): self.db=load()
    def tearDown(self): self.db.close()
    def test_count(self): self.assertEqual(summary(self.db)[0],1000)
    def test_partition(self): self.assertEqual(sum(summary(self.db,d)[0] for d in ['General Surgery','Orthopedics','Cardiac','Neurosurgery']),1000)
    def test_empty(self): self.assertEqual(summary(self.db,start='2027-01-01'),(0,0,0))
    def test_boundary(self):
        self.db.execute('INSERT INTO cases VALUES(1001,\'2026-04-01\',\'Test\',1,0)')
        self.assertEqual(summary(self.db,'Test'),(1,1,1))
if __name__=='__main__': unittest.main()
