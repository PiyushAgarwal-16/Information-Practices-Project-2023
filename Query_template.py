# table1 = Table(title='Colleges')
#             table1.add_column("Name",style='magenta')
#             table1.add_column("Location", style = "bold blue")
#             table1.add_column("Fees", style = "bold red")
#             table1.add_column("Average Package", style = "bold green")
#             table1.add_column("Highest Package", style = "bold yellow")
#             table1.add_column("Placement Percentage", style = "red")
#             table1.add_column("Number of Successful Startups", style = "blue")
#             table1.add_column("Famous Alumni", style = "green")
#             table1.add_column("Exam required for admission", style = "cyan")
#             executer.execute('''SELECT * FROM colleges order by Average_package desc 
#                     LIMIT 5''')
#             R2 = []
#             for y in executer:
#                 y = list(y)
#                 R2.append(y)
#             r2 = []
#             for xyz in R2:
#                 for xyz1 in xyz:
#                     xyz1 = str(xyz1)
#                     r2.append(xyz1)
#                 table1.add_row(r2[0],r2[1],r2[2],r2[3],r2[4],r2[5],r2[6],r2[7],r2[8])
#                 r2.clear()

#             console = Console(record=True)
#             time.sleep(2)
#             console.print(table1)
#             ask_if_want_to_export = input("Do you want to export the results in html format(Yes or No): ").lower()
#             if ask_if_want_to_export == "yes":
#                 console.save_html("Results.html")
#                 print("Your results are export in the file named - Results.html")
#             return options()