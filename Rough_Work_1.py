# Importing module
from tabulate import tabulate as tb
import mysql.connector
 
# Creating connection object
mydb = mysql.connector.connect(
    host = "localhost",
    user = "root",
    password = "Piyush@123"
)
 

# print(mydb)

executer = mydb.cursor()
 
executer.execute("use geeksforgeeks")
# executer.execute("CREATE DATABASE Agarwal")
# executer.execute("show tables")

for x in executer:
    print(x)

executer.execute('''SELECT *
FROM Colleges order by highest_package desc''')
rough = []
for y in executer:
    rough.append(y)


head = ["College Name","Average Package","Highest Package(In Crores)","Number of Successful Startups"]
# print(rough)
print(tb(rough, headers=head, tablefmt="grid"))

# print(rough1)
# print(type(rough1))







# cursor.execute("CREATE TABLE gfg (name VARCHAR(255), user_name VARCHAR(255))")
exit()