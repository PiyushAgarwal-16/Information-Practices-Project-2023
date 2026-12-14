import time
from rich.tree import Tree
from rich import print as rprint
from rich.console import Console
console = Console()
tree = Tree("[blue]College Finder")

data1 = tree.add('[red]Choose from options below: ')

data1.add("[magenta]1. Best colleges for startups")
data1.add("[green]2. Best colleges according to Average package")

data1.add("[purple]3. Best colleges according to Highest package")

data1.add("[blue]4. Best colleges according to placement percentage")

data1.add("[yellow]5. Best colleges according to Fees")

data1.add("[cyan]6. College according to entrace exams")
data1.add("[red]7. Exit")
# console.print(tree)


print("Hello, Here we have compiled data of top engineering college in India".upper())
# time.sleep(4)
print("In this program of ours, you can see the top college in the area of your interest".upper())
# time.sleep(4)
print("Like if you would like to see the engineering college, which have produced most number of successful startups".upper())
# time.sleep(4)
print("1. Best colleges for startups")
# time.sleep(2)
print("2. Best colleges according to Average package")
# time.sleep(2)
print("3. Best colleges according to Highest package")
# time.sleep(2)
print("4. Best colleges according to placement percentage")
# time.sleep(2)
print("5. Best colleges according to Fees")
# time.sleep(2)
print("6. College according to entrace exams")
# time.sleep(2)
print("7. Exit")
