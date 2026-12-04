import sqlite3

db = sqlite3.connect(":memory:")
db.executescript("""
create table updates (loan text, day text, cents integer, primary key (loan,day));
create table month_end (day text primary key);
insert into month_end values ('2026-01-31'),('2026-02-28');
insert into updates values ('L1','2026-01-12',10000),('L1','2026-01-25',9000),
 ('L1','2026-03-01',8000),('L2','2026-02-05',25000);
""")
rows = db.execute("""
with ranked as (
    select m.day as month_end, u.loan, u.cents,
           row_number() over(partition by m.day,u.loan order by u.day desc) as rn
    from month_end m join updates u on u.day <= m.day
)
select month_end,loan,cents from ranked where rn=1 order by 1,2
""").fetchall()
assert rows == [('2026-01-31','L1',9000),('2026-02-28','L1',9000),
                ('2026-02-28','L2',25000)]
for row in rows:
    print(row)
