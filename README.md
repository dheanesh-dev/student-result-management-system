🎓 Student Result Management System (CLI)

A Python-based Command Line Interface (CLI) backend project to manage student results efficiently.
This application demonstrates core backend concepts like CRUD operations, file handling, validation, and modular design using Python.

🚀 Features

➕ Add new student records

📄 View all students

✏️ Update student marks

❌ Delete student records

🔍 Search student by roll number

🧮 Automatic total, percentage, grade & pass/fail calculation

✅ Input validation for marks

💾 Persistent storage using JSON

🛠️ Tech Stack

Language: Python 3

Interface: Command Line (CLI)

Storage: JSON file (data.json)

📁 Project Structure
student-result-management-system/
│
├── main.py        # Entry point & menu handling
├── student.py    # Core logic (CRUD + calculations)
├── utils.py      # Helper/validation functions
├── data.json     # Data storage (initially empty)
├── .gitignore    # Ignored files/folders
└── README.md
▶️ How to Run

Clone the repository

git clone https://github.com/dheanesh-dev/student-result-management-system.git

Navigate to the folder

cd student-result-management-system

Run the application

python main.py
📋 Sample Menu
===== Student Result Management System =====
1. Add Student
2. View Students
3. Update Student Marks
4. Delete Student
5. Search Student
6. Exit
📊 Result Logic

Total: Sum of all subject marks

Percentage: (Total / Maximum Marks) × 100

Result:

PASS → Percentage ≥ 40

FAIL → Percentage < 40

Grade:

A → ≥ 80%

B → ≥ 60%

C → ≥ 40%

D → < 40%

📂 About data.json

The repository contains an empty data.json file:

{}

This ensures:

No personal/student data is shared

Clean setup for new users

Data is created dynamically at runtime

🚀 Future Enhancements

Database integration (SQLite / MySQL)

CSV / PDF export

User authentication

Web version using Flask or FastAPI

👤 Author

Dheaneswaran M