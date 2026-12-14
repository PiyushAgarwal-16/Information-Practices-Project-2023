# Code trial for creating database

import mysql.connector

mydb = mysql.connector.connect(
    host = "localhost",
    user = "root",
    password = "Piyush@123"
)
print(mydb)
executer = mydb.cursor()

print("Setting up database")
executer.execute("Create DATABASE Gangton")
time.sleep(4)
executer.execute("use Gangton")
print("Database setup successful")
time.sleep(2)
print("Creating table")
executer.execute("CREATE TABLE Gangster (Name VARCHAR(255), Location VARCHAR(255), Fees float, Average_Package float, Highest_package float, Placement_Percentage float, Number_of_sucessful_startups int(10), Famous_Alumni varchar(50), Exam_Required_for_admission varchar(50))")
time.sleep(4)
print("Table created successfully")
time.sleep(3)

sql = "INSERT INTO Gangster(Name, Location, Fees, Average_Package, Highest_package, Placement_Percentage, Number_of_sucessful_startups, Famous_Alumni, Exam_Required_for_admission) VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s)"

val = [
("Indian Institute of Technology, Bombay","Bombay","9","22.7","2.1","89.00","1178",'Parag Aggarwal',"JEE Mains,Advance"),
("Indian Institute of Technology, Delhi","Delhi","9","15","2","82.00","1237","Chetan Bhagat","JEE Mains,Advance"),
("Birla Institute of Technology and Science, Pilani","Pilani",'18.8','28.99','1.33','99.90',"1005",'Gaurav Chaudhary' ,"BITSAT"),
("Indian Institute of Technology, Kharagpur","Kharagpur","9.5",'13.1',"2.4",'65.00','898','Sundar Pitchai',"JEE Mains,Advance"),
("Indian Institute of Technology, Kanpur", "Kanpur", "8.68", "33.53", "2.23", "81.00", "808", "H.C Verma", "JEE Mains,Advance"),
("Indian Institute of Technology,  Madras", "Chennai", "10", "21.48", "1.98", "95.00", "744", "Kris Gopalkrishna", "JEE Mains, Advance"),
("IIIT, Bangalore ","Bangalore" ,"21.3","30.78","2.02","96.00",'70','Nithin Kamath','JEE Mains'),
("Indian Institute of Technology, Roorkee","Roorkee","8",'24',"1.65","60.00",'541',"Naveen Jain","JEE Mains,Advance"),
("Indian Institute of Technology, Guwahati","Guwahati",'8',"18","1.39","96.80","238",'Jaspreet Singh' ,"JEE Mains,Advance"),
("University of Delhi","Delhi","1.47","24","0.588","45.00",None,"Amitabh Bachchan","DUET"),
("University of Hyderabad" ,"Hyderabad" ,'0.71','5.16',"0.42","80.00",None,"Girish Saran Agarwal","CUET")
]
executer.executemany(sql, val)
print("Inserting data into table, please wait")
time.sleep(5)
print("Data Successfully infused into the table")

mydb.commit()

time.sleep(3)
executer.execute('select * from gangster')
for y in executer:
    time.sleep(1)
    print(y)