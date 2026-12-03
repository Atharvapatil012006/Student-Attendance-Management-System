# STUDENT ATTENDANCE MANAGEMENT SYSTEM
# SMS Alert + Parent Notification + PRN Search
# + Defaulter List + Attendance Improvement Calculator

subjects = ["Physics", "PSC", "Lab", "Calculus"]

students = []


# 1. STUDENT REGISTRATION
def register_students():

    for i in range(3):

        print("\nEnter Details of Student", i + 1)

        name = input("Enter Student Name: ")
        prn = input("Enter PRN Number: ")
        mobile = input("Enter Student Mobile Number: ")
        parent_mobile = input("Enter Parent Mobile Number: ")

        student = {
            "name": name,
            "prn": prn,
            "mobile": mobile,
            "parent_mobile": parent_mobile,
            "attendance": {}
        }

        students.append(student)

    print("\nAll Students Registered Successfully!")


# 2. SMS NOTIFICATION SYSTEM
def send_sms(student, subject, percentage):

    message = (
        "ATTENDANCE ALERT!\n"
        "Student Name: " + student["name"] + "\n"
        "PRN Number: " + student["prn"] + "\n"
        "Subject: " + subject + "\n"
        "Attendance: " + str(round(percentage, 2)) + "%\n"
        "Warning: Attendance is below 75%.\n"
        "Please attend upcoming lectures regularly."
    )

    print("\n========== STUDENT SMS ==========")
    print("To:", student["mobile"])
    print(message)
    print("Student Alert Generated Successfully!")

    print("\n========== PARENT SMS ==========")
    print("To:", student["parent_mobile"])
    print("Dear Parent,")
    print(message)
    print("Parent Alert Generated Successfully!")


# 3. ATTENDANCE CALCULATION
def mark_attendance():

    for student in students:

        print("\n================================")
        print("Student:", student["name"])
        print("PRN:", student["prn"])
        print("================================")

        for subject in subjects:

            print("\nSubject:", subject)

            try:
                total = int(input("Enter Total Classes: "))
                present = int(input("Enter Classes Attended: "))
            except ValueError:
                print("Please enter valid numbers!")
                continue

            if total <= 0:
                print("Invalid Total Classes!")
                continue

            elif present < 0 or present > total:
                print("Invalid Attendance!")
                continue

            else:

                percentage = (present / total) * 100

                student["attendance"][subject] = {
                    "total": total,
                    "present": present,
                    "percentage": percentage
                }

                print("Attendance:", round(percentage, 2), "%")

                if percentage >= 75:

                    print("Status: Attendance Satisfactory!")

                else:

                    print("WARNING: Attendance Below 75%!")

                    # Send SMS to Student and Parent
                    send_sms(student, subject, percentage)

                    # Calculate Required Lectures
                    required = int(
                        ((75 * total) - (100 * present)) / 25
                    ) + 1

                    print("\nAttendance Improvement Plan")
                    print("Attend", required,
                          "consecutive lectures")
                    print("to achieve attendance above 75%.")


# 4. SEARCH STUDENT USING PRN
def search_student():

    search_prn = input("\nEnter PRN Number to Search: ")

    found = False

    for student in students:

        if student["prn"] == search_prn:

            found = True

            print("\n========== STUDENT DETAILS ==========")
            print("Name:", student["name"])
            print("PRN:", student["prn"])
            print("Mobile:", student["mobile"])

            print("\nSubject-wise Attendance:")

            for subject in subjects:

                if subject in student["attendance"]:

                    percentage = student["attendance"][subject]["percentage"]

                    print(subject, ":", round(percentage, 2), "%")

                    if percentage < 75:
                        print("Status: Defaulter")

                    else:
                        print("Status: Satisfactory")

                else:
                    print(subject, ": Not Recorded")

            break

    if found == False:
        print("\nStudent Not Found!")
        print("Please Check the PRN Number.")


# 5. AUTOMATIC DEFAULTER LIST
def defaulter_list():

    print("\n========== DEFAULTER STUDENT LIST ==========")

    count = 0

    for student in students:

        for subject in subjects:

            if subject in student["attendance"]:

                percentage = student["attendance"][subject]["percentage"]

                if percentage < 75:

                    count = count + 1

                    print("\nDefaulter Number:", count)
                    print("Student Name:", student["name"])
                    print("PRN Number:", student["prn"])
                    print("Subject:", subject)
                    print("Attendance:", round(percentage, 2), "%")
                    print("Status: Below 75%")

    if count == 0:
        print("\nNo Defaulters Found!")
        print("All Recorded Attendance is Satisfactory.")

    print("\nTotal Defaulter Entries:", count)


# 6. FINAL ATTENDANCE REPORT
def attendance_report():

    print("\n========== FINAL ATTENDANCE REPORT ==========")

    for student in students:

        print("\nStudent Name:", student["name"])
        print("PRN Number:", student["prn"])

        for subject in subjects:

            if subject in student["attendance"]:

                percentage = student["attendance"][subject]["percentage"]

                print(subject, ":", round(percentage, 2), "%")

            else:
                print(subject, ": Attendance Not Recorded")

    print("\n=============================================")


# 7. MAIN MENU
print("===== STUDENT ATTENDANCE MANAGEMENT SYSTEM =====")

register_students()

mark_attendance()

while True:

    print("\n========== MAIN MENU ==========")
    print("1. Search Student by PRN")
    print("2. Generate Defaulter List")
    print("3. View Final Attendance Report")
    print("4. Exit")

    choice = input("\nEnter Your Choice: ")

    if choice == "1":

        search_student()

    elif choice == "2":

        defaulter_list()

    elif choice == "3":

        attendance_report()

    elif choice == "4":

        print("\nThank You for Using the System!")
        break

    else:

        print("\nInvalid Choice! Please Try Again.")
