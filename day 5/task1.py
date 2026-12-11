# Task
# -------
# Create a new table - emp
#                         |->empID,empName,empDept,empPlace,empCost
# open an existing emp.csv file - read a file content line by line
#  -> split each line into multiple values
#  -> insert splitted output data into DB(Database)
#  -> commit DB
#
# create an interactive user input - read an emp dept from <STDIN>
# search input emp dept details ->fetch the matched records from <DB>
#
# -> Create a new r1.log file - append mode
# -> write empName,empDept,empCost to r1.log file - each field sep by :
# -> close the DB and file.


import sqlite3
import csv

# Connect to database
conn = sqlite3.connect("emp.db")
cur = conn.cursor()

# Create employee table
cur.execute("""
CREATE TABLE IF NOT EXISTS emp(
    empID INTEGER PRIMARY KEY,
    empName TEXT,
    empDept TEXT,
    empPlace TEXT,
    empCost REAL
)
""")

# Read CSV and insert records
try:
    with open("C:/Users/Admin/Documents/training/day 3/emp.csv", "r") as f:
        reader = csv.reader(f)
        next(reader, None)  # Skip header

        for row in reader:
            cur.execute("""
                INSERT OR IGNORE INTO emp
                VALUES (?, ?, ?, ?, ?)
            """, row)

    conn.commit()
    print("Employee records inserted successfully.")

except FileNotFoundError:
    print("emp.csv file not found.")

except sqlite3.Error as e:
    print("Database error:", e)

# Search employee department
emp_dept = input("Enter employee department: ")

cur.execute("""
SELECT empName, empDept, empCost
FROM emp
WHERE empDept = ?
""", (emp_dept,))

rows = cur.fetchall()

# Write results into log file
with open("r1.log", "a") as log_file:

    if rows:
        for row in rows:
            log_file.write(":".join(map(str, row)) + "\n")

        print("Matching records written to r1.log")

    else:
        print("No matching employees found.")

# Close database
conn.close()

print("Database connection closed.")

