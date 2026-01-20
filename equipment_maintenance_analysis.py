import csv

completed = 0
overdue = 0
department_devices = {}

with open("Equipment_Maintenance_Data.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:   # ✅ INSIDE with block
        if row["Status"] == "Completed":
            completed += 1
        else:
            overdue += 1

        dept = row["Department"]
        if dept in department_devices:
            department_devices[dept] += 1
        else:
            department_devices[dept] = 1

print("Maintenance Completed:", completed)
print("Maintenance Overdue:", overdue)
print("Equipment by Department:", department_devices)


