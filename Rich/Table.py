# from tabulate import tabulate as tb
from rich.table import Table
from rich.console import Console
import mysql.connector
mydb = mysql.connector.connect(
host = "localhost",
user = 'root',
password = 'Piyush@123'
)
executer = mydb.cursor()
executer.execute('use piyush')

# if functions 1
table1 = Table(title='Colleges')
table1.add_column("Name",style='magenta')
table1.add_column("Location", style = "bold blue")
table1.add_column("Fees", style = "bold red")
table1.add_column("Average Package", style = "bold green")
table1.add_column("Highest Package", style = "bold yellow")
table1.add_column("Placement Percentage", style = "red")
table1.add_column("Number of Successful Startups",style = "blue on white")
table1.add_column("Famous Alumni", style = "green")
table1.add_column("Exam required for admission", style = "cyan")
executer.execute('''SELECT * FROM colleges order by Number_of_successful_startups desc 
        LIMIT 5''')
R1 = []
for y in executer:
    y = list(y)
    R1.append(y)
# print(R1)
r1 = []
for xyz in R1:
    for xyz1 in xyz:
        xyz1 = str(xyz1)
        r1.append(xyz1)
    table1.add_row(r1[0],r1[1],r1[2],r1[3],r1[4],r1[5],r1[6],r1[7],r1[8])
    r1.clear()

console = Console(record=True)
console.print(table1)
console.save_html('hello.html')
