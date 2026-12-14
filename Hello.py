import time
import mysql.connector
from tabulate import tabulate as tb
mydb = mysql.connector.connect(
    host = "localhost",
    user = "root",
    password = "Piyush@123",
    database = "geeksforgeeks"
)
# print(mydb)
executer = mydb.cursor()

from rich.tree import Tree
from rich import print as rprint
options_tree = Tree("[blue]College Finder")
options = options_tree.add('[red]Choose from options below: ')
options.add("[magenta]1. Best colleges for startups")
options.add("[green]2. Best colleges according to Average package")
options.add("[purple]3. Best colleges according to Highest package")
options.add("[blue]4. Best colleges according to placement percentage")
options.add("[yellow]5. Best colleges according to Fees")
options.add("[cyan]6. College according to entrace exams")
options.add("[red]7. Exit")
def options():
    rprint(options_tree)
    choice = int(input("Enter your choice: "))

    if (choice == 1):
        executer.execute('''SELECT * FROM Colleges order by no_of_successful_startups desc 
    LIMIT 10''')
        R1 = []
        for y in executer:
            R1.append(y)

        Headings = ["College Name","Average Package","Highest Package(In Crores)","Number of Successful Startups"]

        print(tb(R1, headers=Headings, tablefmt="grid"))
        return options()

    elif (choice == 2):
        executer.execute('''SELECT * FROM Colleges order by average_package desc 
    LIMIT 6''')
        R2 = []
        for y in executer:
            R2.append(y)

        Headings = ["College Name","Average Package","Highest Package(In Crores)","Number of Successful Startups"]

        print(tb(R2, headers=Headings, tablefmt="grid"))
        return options()

    elif (choice == 3):
        executer.execute('''SELECT * FROM Colleges order by highest_package desc LIMIT 6''')
        R3 = []
        for y in executer:
            R3.append(y)

        Headings = ["College Name","Average Package","Highest Package(In Crores)","Number of Successful Startups"]

        print(tb(R3, headers=Headings, tablefmt="grid"))
        return options()

    elif (choice == 4):
        pass
        return options()

    elif (choice == 5):
        pass
        return options()

    elif (choice == 6):

        rprint('''[blue]1. JEE Mains(Joint Entrance Exam)
        [green]2. JEE Advance(Joint Entrance Exam)
        [red]3. CUET(Common University Entrance Exam)
        [yellow]4. Others
        [purple]5. Main Menu''')
        sixth = int(input("Enter your choice: "))

        if sixth == 1:
            pass
        elif sixth == 2:
            pass
        elif sixth == 3:
            pass
        elif sixth == 4:
            pass
        elif sixth == 5:
            options()
        else:
            print("Please enter correct number".upper())
        return options()

    elif (choice == 7):
        print("Thanks for using the program")
        time.sleep(4)
        print("Project by Piyush, Raunak, Roopesh of Class XII Science")
        time.sleep(6)
        exit()
    else:
        rprint("[blue]====================================")
        rprint("[red]PLEASE CHOOSE FROM THE OPTIONS BELOW")
        time.sleep(4)
        return options()

options()

