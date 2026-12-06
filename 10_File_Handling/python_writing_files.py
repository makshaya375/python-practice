# #python writing files(.txt,.json,.csv)
# employees=["A","B","C","D"]
# file_path="C:/Users/Admin/Desktop/writing_file_python"
# try:
#     with open(file_path,"w") as file:
#         for employee in employees:
#             file.write(employee + " ")
#             print(f"{file_path} was created")
# except FileExistsError:
#     print(f"{file_path} already exists")
##json => 
# import json
# employees={"A":1,
#           "B":2,
#           "C":3
# }
# file_path="C:/Users/Admin/Desktop/writing_file_python"
# try:
#     with open(file_path,"w") as file:
#         json.dump(employees,file,indent=3)
#         print(f"{file_path} was created")
# except FileExistsError:
#     print(f"{file_path} already exists")
##csv =>

import csv
employees=[["name","age"],
           ["A",11],
           ["B",22],
           ["C",33]]
file_path="C:/Users/Admin/Desktop/writing_file_python"
try:
    with open(file_path,"w" ,newline=" ") as file:
        writer=csv.writer(file)
        for row in employees:
            writer.writerow(row)
        print(f"{file_path} was created")
except Exception:
    print(f"{file_path} already exists")