import csv
import matplotlib.pyplot as plt

completed = 0
overdue = 0
department_devices = {}

with open("Equipment_Maintenance_Data.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        # Count maintenance status
        if row["Status"] == "Completed":
            completed += 1
        else:
            overdue += 1

        # Count department-wise devices
        dept = row["Department"]
        if dept in department_devices:
            department_devices[dept] += 1
        else:
            department_devices[dept] = 1

# ---------- CHART 1: Maintenance Status ----------
status = ["Completed", "Overdue"]
counts = [completed, overdue]

plt.figure()
plt.bar(status, counts)
plt.title("Medical Equipment Maintenance Status")
plt.xlabel("Status")
plt.ylabel("Number of Devices")
plt.show()

# ---------- CHART 2: Department-wise Equipment ----------
departments = list(department_devices.keys())
device_counts = list(department_devices.values())

plt.figure()
plt.bar(departments, device_counts)
plt.title("Department-wise Medical Equipment Count")
plt.xlabel("Department")
plt.ylabel("Number of Devices")
plt.xticks(rotation=45)
plt.show()
