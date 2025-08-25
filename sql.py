import sqlite3

connection = sqlite3.connect("student.db")

#cursor
cursor=connection.cursor()

### create table
table_info="""
Create table STUDENT(NAME VARCHAR(25),CLASS VARCHAR(25),SECTION  VARCHAR(25), MARKS INT);
"""
cursor.execute(table_info)

cursor.execute('''Insert Into STUDENT values('Chandini', 'Gen AI','A',90)''')
cursor.execute('''Insert Into STUDENT values('Rajnish', 'Gen AI','B',95)''')
cursor.execute('''Insert Into STUDENT values('Mani', 'Power BI','A',98)''')
cursor.execute('''Insert Into STUDENT values('Rani', 'WebDEV','B',56)''')
cursor.execute('''Insert Into STUDENT values('Ganesh', 'WebDEV','C',35)''')

###Display All records

print("The inserted Data is")
data = cursor.execute('''Select * From STUDENT''')
for row in data:
    print(row)


### commit changes and close database
connection.commit()
connection.close()