import csv
with open("students.csv","r") as f:
    read=csv.reader(f)
    for i in read:
        print(i)
with open("students.csv",'w') as f:
    write=csv.writer(f)
    
    write.writerow(["id", "name", "marks"])
    write.writerow([1, "Reema", 90])
    write.writerow([2, "Ravi", 85])
with open("students.csv","r") as f:
    read=csv.DictReader(f)
    for i in read:
        print(i)
