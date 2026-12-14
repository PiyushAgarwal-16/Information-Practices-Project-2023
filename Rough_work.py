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


import mysql.connector
# username = input("Please enter your MySQL Username\n-> ")
# mysqlpassword = input("Please enter your MySQL Password\n-> ")

mydb = mysql.connector.connect(
host = "localhost",
user = 'root',
password = 'Piyush@123')

executer = mydb.cursor()

executer.execute('create database balle')
print('database made')
executer.execute('use balle')
executer.execute("CREATE TABLE Colleges (Name VARCHAR(255), Location VARCHAR(255), Fees float, Average_Package float, Highest_package float, Placement_Percentage float, Number_of_successful_startups int(10), Famous_Alumni varchar(50), Exam_Required_for_admission varchar(50)")
print('table created')

sql = "INSERT INTO Colleges(Name, Location, Fees, Average_Package, Highest_package, Placement_Percentage, Number_of_successful_startups, Famous_Alumni, Exam_Required_for_admission) VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s)"

val = [("Indian Institute of Technology Bombay", "Maharastra", "9", "22.7", "2.1", "89", "1178", "Parag Aggarwal ", "JEE "),
("Indian Institute of Technology Delhi", "Delhi", "9", "15", "2", "82", "1237", "Chetan Bhagat", "JEE "),
("Indian Institute of Technology Kharagpur", "West Bengal", "9.5", "13.1", "2.4", "65", "898", "Sundar Pitchai", "JEE "),
("Indian Institute of Technology Kanpur", "Uttar Pradesh", "8.68", "33.53", "2.23", "81", "808", "H.C. Verma", "JEE "),
("Indian Institute of Technology Madras", "Tamil Nadu", "10", "21.48", "1.98", "95", "744", "Kris Gopalkrishna", "JEE "),
("Indian Institute of Technology Bangalore ", "Karnataka", "21.3", "30.78", "2.02", "96", "70", "Nithin Kamath", "JEE "),
("Indian Institute of Technology Roorkee", "Uttarakhand", "8", "24", "1.65", "60", "541", "Naveen Jain", "JEE "),
("Indian Institute of Technology Guwahati", "Assam", "8", "18", "1.39", "96.8", "238", "Jaspreet Singh", "JEE "),
("Indian Institute of Technology Varanasi", "Uttar Pradesh", "8.35", "27.73", "2.05", "71", "108", "Nikesh Arora", "JEE "),
("Indian Institute of Technology Dhanbad", "Jharkhand", "11", "17.3", "0.5", "88.08", "50", "Gulshan Lal Tandon", "JEE "),
("Indian Institute of Technology Ropar", "Punjab", "8", "15", "0.5", "97.5", "80", "Jaswinder Singh", "JEE "),
("Indian Institute of Technology Indore", "Madhya Pradesh", "8.34", "27.82", "0.48", "94.5", "155", "Tejendra Dixit", "JEE "),
("Indian Institute of Technology Bhubansewar", "Odisha", "8", "23", "0.44", "88", "110", "Udit Satija", "JEE "),
("National Institute of Technology Trichy", "Tamil Nadu", "5.71", "24.01", "1", "84.9", "200", "Natarajan Chandrasekaran", "JEE "),
("National Institute of Technology Rourkela", "Odisha", "9.24", "20.88", "0.46", "90", "40", "C.P. Gurnani", "JEE "),
("National Institute of Technology Warangal", "Telangana", "5", "25.5", "0.62", "99.2", "90", "Kartikey Gummakond", "JEE "),
("National Institute of Technology Kurukshetra", "Haryana", "6.8", "8", "21", "88.76", "100", "Shweta Meena", "JEE "),
("National Institute of Technology Karnataka", "Karnataka", "5", "20.95", "0.45", "98", "55", "Rajeev Madhavan", "JEE "),
("National Institute of Technology Nagpur", "Maharastra", "5", "10.36", "0.34", "70", "87", "Sudev Nair", "JEE "),
("National Institute of Technology Durgapur", "West Bengal", "6", "11.26", "0.44", "95.24", "37", "Bikramjit Basu", "JEE "),
("National Institute of Technology Bhopal", "Madhya Pradesh", "5.77", "12.51", "0.62", "98.9", "50", "Rajeev Verma", "JEE "),
("National Institute of Technology Allahabad", "Uttar Pradesh", "6.92", "17", "0.51", "98.39", "40", "Bhrigu Nath Singh", "JEE "),
("National Institute of Technology Hamirpur", "Himachal Pradesh", "5", "12.84", "0.36", "96.43", "78", "Vijay Kumar Thakur", "JEE "),
("National Institute of Technology Slicher", "Assam", "5", "16.46", "0.41", "74.29", "50", "Koushik Guba", "JEE "),
("National Institute of Technology Srinagar", "Jammu and Kashmir", "5", "6.25", "0.22", "90", "67", "Sonam Wangchuk", "JEE "),
("National Institute of Technology Surat", "Gujarat", "6", "14.18", "0.44", "92", "80", "Anshul Kothari", "JEE "),
("National Institute of Technology Patna", "Bihar", "5", "8.93", "1.8", "86", "40", "Nitish Kumar", "JEE "),
("National Institute of Technology Nagaland", "Nagaland", "5", "8", "0.45", "51.5", "29", "Shiva Mittapalli", "JEE "),
("National Institute of Technology Tadepalligudem", "Andhra Pradesh", "7.52", "6.89", "0.16", "60.6", "31", "Mridula Ramesh", "JEE "),
("National Institute of Technology Mizoram", "Mizoram", "5", "7.1", "0.2", "80", "30", "Ramu Gokula Krishna", "JEE "),
("National Institute of Technology Manipur", "Manipur", "5", "9.6", "0.47", "86.36", "78", "V Kungsuanlian", "JEE "),
("National Institute of Technology Yupia", "Arunachal Pradesh", "2.5", "6.2", "0.12", "60", "30", "Rajiv Kumar Garg", "JEE "),
("National Institute of Technology Agartala", "Tripura ", "5", "5", "0.36", "93.85", "50", "Animesh Debnath", "JEE "),
("National Institute of Technology Raipur", "Chhatsgarh", "5", "18", "2", "76.75", "46", "Abhishek Singh", "JEE "),
("National Institute of Technology Sikkim", "Sikkim", "5", "7", "0.18", "80.84", "80", "Mohd Jafar Siddique", "JEE "),
("National Institute of Technology Puducherry", "Puducherry", "5", "8", "0.18", "80", "30", "Dileep Kumar", "JEE "),
("National Institute of Technology Jalandhar", "Punjab", "6", "11.84", "0.2", "85.71", "35", "Uma Shankar", "JEE "),
("Moti Lal Nehru National Institute of Technology", "Uttar Pradesh", "4.72", "25.89", "1.18", "98.39", "95", "Atul Sobdi", "JEE "),
("Malviya Nagar Institute of Technology", " Jaipur", "Rajasthan", "7.34", "15.38", "0.62", "93.02", "71", "Namita Mittal", "JEE "),
("Birla Institute of Technology and Science", " Pilani", "Rajasthan", "18.8", "28.99", "1.33", "99.9", "1005", "Anu Hasan", "BITSAT"),
("Vellore Institute of Technology", "Tamil Nadu", "9", "8.19", "0.64", "95", "50", "Shubhangi Swaroop", "VITDAT"),
("Manipal Institute of Technology", "Karnataka", "14.1", "7", "0.43", "90", "80", "Satya Nadela", "MET"),
("University of Delhi", "Delhi", "1.47", "24", "0.588", "45", "51", "Amitabh Bachchan", "DUET"),
("University of Hyderabad ", "Telangana", "0.71", "5.16", "0.42", "80", "45", "Girish Saran Aggarwal", "CUET"),
("ICT Mumbai", "Maharastra", "4.5", "5", "0.17", "85", "50", "Mukesh Ambani", "JEE"),
("Jadavpur University", "West Bengal", "0.91", "15.5", "1.8", "98", "60", "Anupan Roy", "WBJEE"),
("Amity University", "Uttar Pradesh", "15.28", "5.7", "0.14", "70", "40", "Vivek Bindra", "JEE "),
("Anna University", "Tamil Nadu", "13.4", "6.64", "0.2", "97", "24", "Ravichandran Ashwin", "TANCET"),
("SRM University", "Tamil Nadu", "2", "4.2", "0.4", "98", "40", "Vinay Singhal", "SRMJEE-M")
]
executer.executemany(sql, val)
# executer.execute("Drop database Piyush")

print ('\u2713')