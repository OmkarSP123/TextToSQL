import sqlite3

# connect to sqlite
connection = sqlite3.connect("student.db")

# create a cursor object to insert record, create table, retrive
cursor = connection.cursor()

# create the table
table_info = """
Create table STUDENT(NAME VARCHAR(25), CLASS VARCHAR(25), SECTION VARCHAR(25), MARKS INT);
"""

cursor.execute(table_info)

# insert some more records
cursor.execute('''insert into STUDENT values('krish','data science','A',90)''')
cursor.execute('''insert into STUDENT values('vikas','data science','A',100)''')
cursor.execute('''insert into STUDENT values('vansh','data science','A',50)''')
cursor.execute('''insert into STUDENT values('yash','data science','A',80)''')
cursor.execute('''insert into STUDENT values('raj','data science','A',35)''')

# display all records
print("The inserted records are")

data = cursor.execute('''select * from STUDENT''')

for row in data:
    print(row)

# close con
connection.commit()
connection.close()