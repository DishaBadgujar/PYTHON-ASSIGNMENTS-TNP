#ENROLLMENT:0176EC231010
#NAME:DISHA BADGUJAR
#BATCH:6
#BATCH TIME:MTF(12:10 TO 1:50)

student_data = {}      
logged_user = ''       
logged = False         


def register():
    global student_data
    print("\n   Student Registration  ")

    username = input("Enter username: ")
    if username in student_data:
        print("This  Username already exists")
        return main()

    password = input("Enter password: ")
    name = input("Enter Full Name: ")
    roll_no = input("Enter Roll Number: ")
    email = input("Enter the  Email: ")
    phone = input("Enter the Phone no.: ")
    dob = input("Date of Birth (DD-MM-YYYY): ")
    gender = input("Gender: ")
    course = input("Course: ")
    branch = input("Enter your Branch: ")
    year = input("enter your Year: ")
   

    student_data[username] = {
        "password": password,
        "name": name,
        "roll_no": roll_no,
        "email": email,
        "phone": phone,
        "dob": dob,
        "gender": gender,
        "course": course,
        "branch": branch,
        "year": year,
    }

    print("\n      Registration done!")
    main()


def login():
    global logged_user, logged
    print("Login")
    if logged:
        print("Already logged in as " + logged_user)
        return main()
    username = input("Enter username: ")
    password = input("Enter password: ")
    if username in student_data and student_data[username]["password"] == password:
        logged_user = username
        logged = True
        print("Welcome" + student_data[username]['name'] + "!")
    else:
        print("Invalid username or password.")
    main()


def show_profile():
    global logged_user, logged
    print("Profile")
    if not logged:
        print("Please login first.")
        return main()
    for key, value in student_data[logged_user].items():
        if key != "password":
            print(key + ":" + str(value))
    main()


def update_profile():
    global logged_user, logged
    print("\n   Update Profile   ")
    if not logged:
        print("Please login first.")
        return main()
    profile = student_data[logged_user]
    for key, value in profile.items():
        if key != "password":
            inp = input(key + " (" + str(value) + ") [Press Enter to keep same]: ")
            if inp != "":
                profile[key] = inp
    student_data[logged_user] = profile
    print("Profile updated successfully.")
    main()
    


def logout():
    global logged_user, logged
    print("\n  Logout")

    if not logged:
        print(" No user is logged in.")
    else:
        print(student_data[logged_user]['name']  + " logged out successfully.")
        logged_user = ''
        logged = False

    main()


def terminate():
    print("Exiting the regitration!")
    exit()


def main():
    print("\n  Welcome in LNCT ")
    response = input('''
        Choose option:
        1. Registration
        2. Login
        3. Profile
        4. Update profile
        5. Logout
        6. Main Menu
        7. Exit

            select option 1/2/3/4/5/6/7: ''')

    if response == '1':
        register()
    elif response == '2':
        login()
    elif response == '3':
        show_profile()
    elif response == '4':
        update_profile()
    elif response == '5':
        logout()
    elif response == '6':
        main()
    elif response == '7':
        terminate()
    else:
        print(" Invalid Choice, Please select correct option")
        main()

main()
