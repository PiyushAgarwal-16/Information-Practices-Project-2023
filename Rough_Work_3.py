import mysql.connector
mydb = mysql.connector.connect(
    host = "localhost",
    user = "root",
    password = "Piyush@123",
    database = "geeksforgeeks"
)

print(mydb)


executer = mydb.cursor()
# executer.execute("INSERT INTO colleges VALUES ('Indian Institute of Technology, Madras', 21.48, 1.98, 744)")

# sql = "INSERT INTO colleges (name, average_package,highest_package,no_of_successful_startups) VALUES (%s, %s,%s, %s)"
# val = [
# ('IIIT, Bangalore',30.78,2.02,70),
# ('Indian Institute of Technology, Roorkee', 24, 1.65, 541),
# ('Indian Institute of Technology, Guwahati', 18, 1.39, 238),
# ('University of Delhi', 24, 0.588,None),
# ('University of Hyderabad', 5.16, 0.42,None)
# ]

# executer.executemany(sql, val)

mydb.commit()
executer.execute("Select * from colleges")
for x in executer:
    print(x)