# import csv

# passed =0 
# with open("student_performance.csv","r",newline="")as file:
#     reader = csv.reader(file)
#     header = next(reader)
#     print(header)

#     for row in reader:
#         district = row[1]
#         results = row[12]

#         if district == "Chitwan" and results == "Pass":
#             passed = passed + 1

# print("Number of passed students from Chitwan:", passed)



import csv

count = 0

with open("student_performance.csv","r",newline="")as file:
    reader = csv.reader(file)
    header = next(reader)
    print(header)

    for row in reader:
        district = row[2]
        results = row[12]

if district == "Butwal" and results  == "Pass":
    count = count +1

    print ("Number of passed students from Butwal:", count)