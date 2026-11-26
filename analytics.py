import csv, random, sqlite3
from pathlib import Path
from datetime import date, timedelta

DATA = Path(__file__).with_name('cases.csv')

def generate(path=DATA):
    rng = random.Random(42)
    with open(path, 'w', newline='') as f:
        w=csv.writer(f); w.writerow(['case_id','date','department','trays','minutes_before_case'])
        for i in range(1000):
            dept=rng.choice(['General Surgery','Orthopedics','Cardiac','Neurosurgery'])
            w.writerow([i+1,date(2026,1,1)+timedelta(days=rng.randrange(90)),dept,rng.randint(1,12),rng.randint(-45,90)])

def load(path=DATA):
    db=sqlite3.connect(':memory:')
    db.execute('CREATE TABLE cases(case_id INTEGER PRIMARY KEY,date TEXT,department TEXT,trays INTEGER,minutes_before_case INTEGER)')
    with open(path,newline='') as f:
        db.executemany('INSERT INTO cases VALUES(?,?,?,?,?)', (tuple(r.values()) for r in csv.DictReader(f)))
    return db

def summary(db, department='All', start='0000-01-01', end='9999-12-31'):
    return db.execute('''SELECT COUNT(*), COALESCE(SUM(CASE WHEN minutes_before_case >= 0 THEN 1 ELSE 0 END),0), COALESCE(SUM(trays),0) FROM cases WHERE (?='All' OR department=?) AND date BETWEEN ? AND ?''',(department,department,start,end)).fetchone()

if __name__=='__main__':
    generate(); db=load(); print(summary(db)); db.close()
