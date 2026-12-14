from rich.tree import Tree
from rich import print


tree = Tree("[blue]College Finder")

data1 = tree.add('[red]Choose from options below: ')
data1.add("[magenta]1. Best colleges for startups")
data1.add("[green]2. Best colleges according to Average package")
data1.add("[purple]3. Best colleges according to Highest package")
data1.add("[blue]4. Best colleges according to placement percentage")
data1.add("[yellow]5. Best colleges according to Fees")
data1.add("[cyan]6. College according to entrace exams")
data1.add("[red]7. Exit")


print(tree)
