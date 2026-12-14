import time
from tabulate import tabulate as tb
import mysql.connector
mydb = mysql.connector.connect(
    host = "localhost",
    user = "root",
    password = "Piyush@123"
)
print(mydb)


executer = mydb.cursor()
executer.execute("use geeksforgeeks")

executer.execute('''SELECT * FROM Colleges order by no_of_successful_startups desc 
LIMIT 4''')
R1 = []
for y in executer:
    R1.append(y)

Headings = ["College Name","Average Package","Highest Package","Number of Successful Startups"]

print(tb(R1, headers=Headings, tablefmt="grid"))
