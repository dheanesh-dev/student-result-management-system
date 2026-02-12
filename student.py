import json
import os

DATA_FILE = "data.json"


# ---------- Helper functions ----------

def load_data():
    if not os.path.exists(DATA_FILE):
        return {}
    with open(DATA_FILE, "r") as file:
        return json.load(file)


def save_data(data):
    with open(DATA_FILE, "w") as file:
        json.dump(data, file, indent=4)


def get_valid_marks(subject):
    while True:
        try:
            marks = int(input(f"{subject} marks (0-100): "))
            if 0 <= marks <= 100:
                return marks
            else:
                print("❌ Marks must be between 0 and 100")
        except ValueError:
            print("❌ Enter numbers only")


def calculate_result(maths, science, english):
    total = maths + science + english
    percentage = (total / 300) * 100

    if percentage >= 40:
        result = "PASS"
    else:
        result = "FAIL"

    if percentage >= 80:
        grade = "A"
    elif percentage >= 60:
        grade = "B"
    elif percentage >= 40:
        grade = "C"
    else:
        grade = "D"

    return total, percentage, result, grade


# ---------- Student functions ----------

def add_student():
    data = load_data()

    roll_no = input("Enter roll number: ").strip()
    if not roll_no:
        print("❌ Roll number cannot be empty")
        return

    if roll_no in data:
        print("❌ Student already exists")
        return

    name = input("Enter name: ").strip()
    if not name:
        print("❌ Name cannot be empty")
        return

    maths = get_valid_marks("Maths")
    science = get_valid_marks("Science")
    english = get_valid_marks("English")

    total, percentage, result, grade = calculate_result(maths, science, english)

    data[roll_no] = {
        "name": name,
        "maths": maths,
        "science": science,
        "english": english,
        "total": total,
        "percentage": round(percentage, 2),
        "result": result,
        "grade": grade
    }

    save_data(data)
    print("✅ Student added successfully")


def view_students():
    data = load_data()

    if not data:
        print("❌ No student records found")
        return

    for roll_no, s in data.items():
        print("-" * 35)
        print("Roll No    :", roll_no)
        print("Name       :", s["name"])
        print("Maths      :", s["maths"])
        print("Science    :", s["science"])
        print("English    :", s["english"])
        print("Total      :", s["total"])
        print("Percentage :", s["percentage"], "%")
        print("Result     :", s["result"])
        print("Grade      :", s["grade"])


def delete_student():
    data = load_data()

    roll_no = input("Enter roll number to delete: ").strip()
    if roll_no not in data:
        print("❌ Student not found")
        return

    del data[roll_no]
    save_data(data)
    print("✅ Student deleted successfully")


def update_student_marks():
    data = load_data()

    roll_no = input("Enter roll number to update marks: ").strip()
    if roll_no not in data:
        print("❌ Student not found")
        return

    maths = get_valid_marks("Maths")
    science = get_valid_marks("Science")
    english = get_valid_marks("English")

    total, percentage, result, grade = calculate_result(maths, science, english)

    data[roll_no]["maths"] = maths
    data[roll_no]["science"] = science
    data[roll_no]["english"] = english
    data[roll_no]["total"] = total
    data[roll_no]["percentage"] = round(percentage, 2)
    data[roll_no]["result"] = result
    data[roll_no]["grade"] = grade

    save_data(data)
    print("✅ Student marks updated successfully")


def search_student():
    data = load_data()

    roll_no = input("Enter roll number to search: ").strip()
    if roll_no not in data:
        print("❌ Student not found")
        return

    s = data[roll_no]
    print("\n------ Student Details ------")
    print("Roll No    :", roll_no)
    print("Name       :", s["name"])
    print("Maths      :", s["maths"])
    print("Science    :", s["science"])
    print("English    :", s["english"])
    print("Total      :", s["total"])
    print("Percentage :", s["percentage"], "%")
    print("Result     :", s["result"])
    print("Grade      :", s["grade"])
    print("-----------------------------")
