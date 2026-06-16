import sqlite3

# ==========================================
# EXERCISE 1: Create database and staff table
# ==========================================

conn = sqlite3.connect("company.db")
cursor = conn.cursor()

cursor.execute(
    """
    CREATE TABLE IF NOT EXISTS staff (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        salary REAL NOT NULL
    )
"""
)
conn.commit()
print("Database and 'staff' table created successfully.\n")


# ==========================================
# EXERCISE 2: Insert 3 staff records
# ==========================================
staff_data = [("Mr. Yusuf", 65000.00), ("Ataba", 58000.00), ("Umar", 72000.00)]

# Using executemany to cleanly insert multiple rows
cursor.executemany("INSERT INTO staff (name, salary) VALUES (?, ?)", staff_data)
conn.commit()
print("3 staff records inserted successfully.\n")


# ==========================================
# EXERCISE 3: Display all staff records
# ==========================================
def display_all_staff(msg):
    print(f"--- {msg} ---")
    cursor.execute("SELECT * FROM staff")
    records = cursor.fetchall()
    for row in records:
        print(f"ID: {row[0]} | Name: {row[1]} | Salary: ${row[2]:,.2f}")
    print("-" * (len(msg) + 8) + "\n")


display_all_staff("Current Staff Records")


# ==========================================
# EXERCISE 4: Update one staff salary
# ==========================================
# Let's give ataba (ID: 2) a raise to 62000.00
new_salary = 62000.00
target_id = 2

cursor.execute("UPDATE staff SET salary = ? WHERE id = ?", (new_salary, target_id))
conn.commit()
print(f"Updated salary for Staff ID {target_id}.\n")


display_all_staff("Staff Records After Salary Update")


# ==========================================
# EXERCISE 5: Delete one staff record
# ==========================================
delete_id = 3

cursor.execute("DELETE FROM staff WHERE id = ?", (delete_id,))
conn.commit()
print(f"Deleted Staff ID {delete_id}.\n")

display_all_staff("Final Staff Records")


conn.close()