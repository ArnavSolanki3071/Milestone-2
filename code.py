FILE_NAME = "attendance_data.txt"

students = {}
attendance = {}


def load_data():
    """Load saved records from the text file (if it exists)."""
    try:
        file = open(FILE_NAME, "r")
        for line in file:
            parts = line.strip().split(",")
            if parts[0] == "S" and len(parts) == 3:
                students[parts[1]] = parts[2]
            elif parts[0] == "A" and len(parts) == 4:
                date = parts[1]
                if date not in attendance:
                    attendance[date] = {}
                attendance[date][parts[2]] = parts[3]
        file.close()
        print("Previous records loaded.")
    except FileNotFoundError:
        print("No saved records found. Starting fresh.")


def save_data():
    """Save all records to the text file."""
    try:
        file = open(FILE_NAME, "w")
        for sid in students:
            file.write("S," + sid + "," + students[sid] + "\n")
        for date in attendance:
            for sid in attendance[date]:
                file.write("A," + date + "," + sid + "," + attendance[date][sid] + "\n")
        file.close()
    except OSError:
        print("Error: could not save the data.")


def add_student():
    sid = input("Enter student ID: ").strip().upper()
    if sid == "" or "," in sid:
        print("ID cannot be empty or contain commas.")
        return
    if sid in students:
        print("This ID already exists.")
        return
    name = input("Enter student name: ").strip().title()
    if name == "" or "," in name:
        print("Name cannot be empty or contain commas.")
        return
    students[sid] = name
    save_data()
    print("Student added.")


def show_students():
    if len(students) == 0:
        print("No students registered yet.")
        return
    print("\nID\tName")
    for sid in students:
        print(sid + "\t" + students[sid])


def mark_attendance():
    if len(students) == 0:
        print("Add students first.")
        return
    date = input("Enter date (YYYY-MM-DD): ").strip()
    if len(date) != 10 or date[4] != "-" or date[7] != "-":
        print("Invalid date format.")
        return
    if date in attendance:
        print("Attendance for this date is already recorded.")
        return

    record = {}
    for sid in students:
        while True:
            status = input(sid + " " + students[sid] + " (P/A): ").strip().upper()
            if status == "P" or status == "A":
                record[sid] = status
                break
            print("Please enter only P or A.")
    attendance[date] = record
    save_data()
    print("Attendance saved.")


def view_student():
    sid = input("Enter student ID: ").strip().upper()
    if sid not in students:
        print("Student not found.")
        return

    # count classes
    total = 0
    attended = 0
    for date in attendance:
        if sid in attendance[date]:
            total = total + 1
            if attendance[date][sid] == "P":
                attended = attended + 1

    # calculate percentage
    if total == 0:
        percent = 0
    else:
        percent = attended / total * 100

    # ask threshold
    threshold = 75
    value = input("Enter threshold % (press Enter for 75): ").strip()
    if value != "":
        try:
            threshold = float(value)
        except ValueError:
            print("Invalid number. Using 75.")

    print("\nStudent ID:", sid)
    print("Student Name:", students[sid])
    print("Total Classes Conducted:", total)
    print("Classes Attended:", attended)
    print("Classes Absent:", total - attended)
    print("Attendance Percentage: " + str(round(percent, 2)) + "%")
    if percent < threshold:
        print("Attendance Status: Below the " + str(threshold) + "% threshold")
    else:
        print("Attendance Status: Meets the " + str(threshold) + "% threshold")

    print("\nDate-wise record:")
    for date in sorted(attendance):
        if sid in attendance[date]:
            if attendance[date][sid] == "P":
                print(date + " - Present")
            else:
                print(date + " - Absent")


def show_all_percentages():
    if len(students) == 0:
        print("No students registered yet.")
        return
    print("\nID\tName\tAttended/Total\tPercentage")
    for sid in students:
        total = 0
        attended = 0
        for date in attendance:
            if sid in attendance[date]:
                total = total + 1
                if attendance[date][sid] == "P":
                    attended = attended + 1

        if total == 0:
            percent = 0
        else:
            percent = attended / total * 100

        print(sid + "\t" + students[sid] + "\t" + str(attended) + "/" + str(total)
              + "\t\t" + str(round(percent, 2)) + "%")


def low_attendance():
    threshold = 75
    value = input("Enter threshold % (press Enter for 75): ").strip()
    if value != "":
        try:
            threshold = float(value)
        except ValueError:
            print("Invalid number. Using 75.")

    found = False
    print("\nStudents below " + str(threshold) + "%:")
    for sid in students:
        total = 0
        attended = 0
        for date in attendance:
            if sid in attendance[date]:
                total = total + 1
                if attendance[date][sid] == "P":
                    attended = attended + 1

        if total == 0:
            percent = 0
        else:
            percent = attended / total * 100

        if percent < threshold:
            print(sid + " - " + students[sid] + " - " + str(round(percent, 2)) + "%")
            found = True
    if not found:
        print("No student is below the threshold.")


def main():
    load_data()
    while True:
        print("\n===== ATTENDANCE MANAGEMENT SYSTEM =====")
        print("1. Add student")
        print("2. Show all students")
        print("3. Mark attendance")
        print("4. View a student's attendance")
        print("5. Show attendance percentages")
        print("6. Show low attendance students")
        print("7. Exit")
        choice = input("Enter your choice (1-7): ").strip()

        if choice == "1":
            add_student()
        elif choice == "2":
            show_students()
        elif choice == "3":
            mark_attendance()
        elif choice == "4":
            view_student()
        elif choice == "5":
            show_all_percentages()
        elif choice == "6":
            low_attendance()
        elif choice == "7":
            save_data()
            print("Data saved. Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")
            
main()
