import json, sqlite3
students=[(1,"Rahul","CSE",4,"rahul@example.com",8.7),(2,"Priya","ISE",4,"priya@example.com",9.1),(3,"Amit","ECE",3,"amit@example.com",7.8)]
con=sqlite3.connect(":memory:")
con.execute("CREATE TABLE student(id INTEGER PRIMARY KEY,name TEXT,department TEXT,semester INT,email TEXT,cgpa REAL)")
con.executemany("INSERT INTO student VALUES(?,?,?,?,?,?)",students)
print("SQLite table")
for row in con.execute("SELECT * FROM student"): print(row)
print("\nStudents with CGPA >= 8.5")
for row in con.execute("SELECT name,cgpa FROM student WHERE cgpa>=8.5"): print(row)
print("\nMongoDB-style JSON documents")
print(json.dumps([dict(student_id=a,name=b,department=c,semester=d,email=e,cgpa=g) for a,b,c,d,e,g in students],indent=2))
con.close()
