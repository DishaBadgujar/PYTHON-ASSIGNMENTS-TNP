#NAME:DISHA BADGUJAR
#ENROLLMENT: 0176EC231010
#BATCH6 MTF(12:10 TO 1:50)

#STUDENT MANAGEMENT SYSTEM
#MY SQL CODE:
CREATE DATABASE studentdb;

USE studentdb;

CREATE TABLE students (
    roll INT PRIMARY KEY,
    name VARCHAR(50),
    course VARCHAR(50),
    marks INT
);

#PYTHON CODE:
import mysql.connector

# MySQL Connection
con = mysql.connector.connect(
    host="localhost",
    user="root",
    password="password",  
    database="studentdb"
)

cursor = con.cursor()

def add_student():
    roll = int(input("Enter Roll No: "))
    name = input("Enter Name: ")
    course = input("Enter Course: ")
    marks = int(input("Enter Marks: "))

    sql = "INSERT INTO students (roll, name, course, marks) VALUES (%s, %s, %s, %s)"
    values = (roll, name, course, marks)
    cursor.execute(sql, values)
    con.commit()
    print("Student Added Successfully!")

def view_students():
    cursor.execute("SELECT * FROM students")
    data = cursor.fetchall()
    print("\n--- Student Records ---")
    for row in data:
        print("Roll:", row[0], "| Name:", row[1], "| Course:", row[2], "| Marks:", row[3])

def search_student():
    roll = int(input("Enter Roll No to Search: "))
    cursor.execute("SELECT * FROM students WHERE roll=%s", (roll,))
    data = cursor.fetchone()
    
    if data:
        print("Roll:", data[0], "| Name:", data[1], "| Course:", data[2], "| Marks:", data[3])
    else:
        print(" SORRY! Student Not Found!")

def update_student():
    roll = int(input("Enter Roll No to Update: "))
    name = input("Enter New Name: ")
    course = input("Enter New Course: ")
    marks = int(input("Enter New Marks: "))

    cursor.execute("UPDATE students SET name=%s, course=%s, marks=%s WHERE roll=%s",
                   (name, course, marks, roll))
    con.commit()
    print("Student Updated Successfully!")

def delete_student():
    roll = int(input("Enter Roll No to Delete: "))
    cursor.execute("DELETE FROM students WHERE roll=%s", (roll,))
    con.commit()
    print("Student Deleted Successfully!")

# Menu
while True:
    print("\n===== Student Management System =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = int(input("Enter choice: "))

    if choice == 1:
        add_student()
    elif choice == 2:
        view_students()
    elif choice == 3:
        search_student()
    elif choice == 4:
        update_student()
    elif choice == 5:
        delete_student()
    elif choice == 6:
        break
    else:
        print("Invalid Option!")
