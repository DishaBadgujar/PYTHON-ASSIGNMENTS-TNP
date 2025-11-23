import random
import datetime
import json
import os
import student_register


students = {}
logged_in_user = None

# --- Load students from file ---
def load_students():
    global students
    if os.path.exists("students.txt"):
        with open("students.txt", "r") as f:
            students = json.load(f)
    else:
        students = {}

# --- Save students details  to file ---
def save_students():
    with open("students.txt", "w") as f:
        json.dump(students, f)


SCORES_FILE = "scores.txt"

# ---------------- SAVE SCORE ----------------
def save_score(username, category, score, total):
    with open(SCORES_FILE, "a") as f:
        f.write(username + "," + category + "," + str(score) + "/" + str(total) + "," + str(datetime.datetime.now()) + "\n")

# ---------------- QUIZ QUESTIONS ----------------
quiz_data = {
    "DSA": [
        ("What is the time complexity of binary search?", "a) O(n)", "b) O(log n)", "c) O(n^2)", "d) O(1)", "b"),
        ("Which data structure uses FIFO?", "a) Stack", "b) Queue", "c) Tree", "d) Graph", "b"),
        ("Which sorting algorithm is fastest on average?", "a) Bubble Sort", "b) Merge Sort", "c) Quick Sort", "d) Insertion Sort", "c"),
        ("Which data structure uses LIFO?", "a) Queue", "b) Stack", "c) Array", "d) Graph", "b"),
        ("Which of these is not a linear data structure?", "a) Stack", "b) Queue", "c) Tree", "d) Array", "c")
    ],
    "DBMS": [
        ("Which of these is a DBMS?", "a) Windows", "b) MySQL", "c) Chrome", "d) Android", "b"),
        ("SQL stands for?", "a) Simple Query Language", "b) Structured Query Language", "c) Sequential Query Language", "d) Statement Query Language", "b"),
        ("Primary key is?", "a) Unique identifier", "b) Duplicate key", "c) Random key", "d) None", "a"),
        ("Which command removes a table?", "a) DELETE", "b) DROP", "c) REMOVE", "d) ERASE", "b"),
        ("Which is not a DBMS?", "a) Oracle", "b) MongoDB", "c) C++", "d) SQL Server", "c")
    ],
    "PYTHON": [
        ("Which keyword define a function in Python?", "a) def", "b) func", "c) define", "d) lambda", "a"),
        ("What is output of print(2**3)?", "a) 6", "b) 8", "c) 9", "d) 7", "b"),
        ("Which of these is immutable?", "a) List", "b) Tuple", "c) Dictionary", "d) Set", "b"),
        ("What function is used for input?", "a) input()", "b) scan()", "c) get()", "d) read()", "a"),
        ("Python is a?", "a) Low-level language", "b) Assembly language", "c) High-level language", "d) Machine language", "c"),
        ("Who invented python?", "a)Guido Van rosuum ", "b)Charles Babbbage", "c)James Gosling ", "d)Dennis Ritchie", "a")   ]
}

# ---------------- QUIZ FUNCTION ----------------
def attempt_quiz(username):
    print("\n--- Quiz Categories options ---")
    print("1. DSA\n2. DBMS\n3. PYTHON")
    choice = input("Choose category: ")

    if choice == "1":
        category = "DSA"
    elif choice == "2":
        category = "DBMS"
    elif choice == "3":
        category = "PYTHON"
    else:
        print("Invalid choice!")
        return

    questions = random.sample(quiz_data[category], 5)
    score = 0
    qno = 1
    for q in questions:
        print("\nQ" + str(qno) + ". " + q[0])
        print(q[1])
        print(q[2])
        print(q[3])
        print(q[4])
        ans = input("Your answer (a/b/c/d): ").lower()
        if ans == q[5]:
            score += 1
        qno += 1

    print("\nYou scored " + str(score) + "/5 in " + category + " quiz!")
    save_score(username, category, score, 5)

# ---------------- VIEW SCORES ----------------
def view_scores(username):
    print("\n--- Your Quiz Scores ---")
    if not os.path.exists(SCORES_FILE):
        print("No scores yet!")
        return
    with open(SCORES_FILE, "r") as f:
        lines = f.readlines()
        found = False
        for line in lines:
            parts = line.strip().split(",")
            if parts[0] == username:
                print("Category: " + parts[1] + " | Marks: " + parts[2] + " | Date: " + parts[3])
                found = True
        if not found:
            print("No scores found for you.")

# ---------------- ADMIN MENU ----------------
def admin_menu():
    while True:
        print("\n--- ADMIN MENU ---")
        print("1. View All Students\n2. View All Scores\n3. Add New Question\n4. Logout")
        ch = input("Enter your choice: ")

        if ch == "1":
            if os.path.exists("students.txt"):
                with open("students.txt", "r") as f:
                    data = json.load(f)
                    for u in data:
                        print(u + " - " + data[u]["name"] + " (" + data[u]["branch"] + ")")
            else:
                print("No students have registered.")

        elif ch == "2":
            if os.path.exists(SCORES_FILE):
                with open(SCORES_FILE, "r") as f:
                    print(f.read())
            else:
                print("No scores yet.")

        elif ch == "3":
            print("\n--- Add New Question ---")
            print("Select Category: 1.DSA  2.DBMS  3.PYTHON")
            cat_choice = input("Enter choice: ")
            if cat_choice == "1":
                category = "DSA"
            elif cat_choice == "2":
                category = "DBMS"
            elif cat_choice == "3":
                category = "PYTHON"
            else:
                print("Invalid choice!")
                continue

            q = input("Enter Question: ")
            a = input("Option a: ")
            b = input("Option b: ")
            c = input("Option c: ")
            d = input("Option d: ")
            ans = input("Correct answer (a/b/c/d): ").lower()

            quiz_data[category].append((q, "a) " + a, "b) " + b, "c) " + c, "d) " + d, ans))
            print("Question added successfully!")

        elif ch == "4":
            print("Admin logged out.")
            break
        else:
            print("Invalid choice!")

# ---------------- STUDENT MENU ----------------
def student_menu(username):
    while True:
        print("\n1. Attempt Quiz\n2. View Scores\n3. View Profile\n4. Update Profile\n5. Logout")
        choice = input("Enter choice: ")
        if choice == "1":
            attempt_quiz(username)
        elif choice == "2":
            view_scores(username)
        elif choice == "3":
            student_module.logged_in_user = username
            student_module.show_profile()
        elif choice == "4":
            student_module.logged_in_user = username
            student_module.update_profile()
        elif choice == "5":
            print(username + " logged out.")
            break
        else:
            print("Invalid choice!")

# ---------------- MAIN ----------------
load_student
def main():
    student_module.load_students()
    print("\nWelcome to Quiz App (Assignment 3)\n")
    while True:
        print("1. Register\n2. Login\n3. Exit")
        choice = input("Enter choice: ")
        if choice == "1":
            student_module.register_student()
        elif choice == "2":
            username = input("Username: ")
            password = input("Password: ")

            if username == "admin" and password == "admin123":
                admin_menu()
            elif username in student_module.students and student_module.students[username]["password"] == password:
                print("Welcome " + student_module.students[username]["name"] + "!")
                student_menu(username)
            else:
                print("Invalid credentials!")
        elif choice == "3":
            print("Exiting program...")
            break
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()
