import sqlite3
from pathlib import Path
file = (Path(__file__).parent.parent / "input" / "input.txt").read_text()
nums = list(map(int, file.splitlines()))
print(nums)

conn = sqlite3.connect("example.db")
cursor = conn.cursor()

cursor.execute("""
                CREATE TABLE IF NOT EXISTS nums (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                num INTEGER)
               """)

for i in nums:
    cursor.execute("INSERT into nums(num) values(?)" , (i,))
    
cursor.execute("""
               SELECT num, COUNT(*) as freq
               From nums
               group by num
               order by freq desc
               limit 3
               """)
result = cursor.fetchall()
ans = 1
for i in result:
    ans *=i[0]
print(ans)