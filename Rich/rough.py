# import time

# from rich.live import Live
# from rich.table import Table

# table = Table()
# table.add_column("Row ID")
# table.add_column("Description")
# table.add_column("Level")

# with Live(table, refresh_per_second=4):  # update 4 times a second to feel fluid
#     for row in range(12):
#         time.sleep(0.4)  # arbitrary delay
#         # update the renderable internally
#         table.add_row(f"{row}", f"description {row}", "[red]ERROR")



hello = 392.23
print(hello)
hello = str(hello)
print(type(hello))
print(hello)