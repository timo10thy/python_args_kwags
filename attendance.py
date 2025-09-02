"""
Attendance Register

Task:
- Track attendance of students.
- Use a dictionary { "student_id": {"name": str, "present_days": list, "absent_days": list} }
- Functions to mark attendance, check history, and get reports.
- Use your head/logic to mark multiple students at once.
- Use **kwargs for flexible reporting (e.g., only_present=True).

// NOT FOR THIS ASSIGNMENT
Future OOP Extension:
- Student class with mark_present() and mark_absent().
- AttendanceRegister class that manages records.
"""

import datetime
attendance = {}
def register_student(student_id, name):
	student_id = student_id.lower()	
	if student_id not in attendance:
		attendance[student_id] = {
			"name": name,
			"present_days": [],
			"absent_days": []
		}
		return f"Student {name} registered successfully"
	else:
		return f"Student ID {student_id} already exists."
def mark_present(student_ids):
	today = str(datetime.date.today())
	for ids in student_ids:
		ids = ids.lower()
		if ids in attendance:
			if today not in attendance[ids]["present_days"]:
				attendance[ids]["present_days"].append(today)
			if today in attendance[ids]["absent_days"]:
				attendance[ids]["absent_days"].remove(today)
		else:
			print(f"Student ID {ids} not found")
def mark_absent(student_ids):
	"""Mark multiple students as absent for today."""
	today = str(datetime.date.today())
	for ids in student_ids:
		ids = ids.lower()
		if ids in attendance:
			if today not in attendance[ids]["absent_days"]:
				attendance[ids]["absent_days"].append(today)
			if today in attendance[ids]["present_days"]:
				attendance[ids]["present_days"].remove(today)
		else:
			print(f"Student ID {ids} not found")
print(register_student("S001", "tom"))
print(register_student("S002", "mimi"))
print(register_student("S003", "jerry"))
print("__________________________________")
mark_present(["S001", "S002"])
mark_absent(["S003"])
print("_________________________________")
print("\nFinal Attendance Register:")
print("____________________________")
print(attendance)
def get_report(**kwargs):
	"""Generate attendance report with optional filters.
	   Filters:
	   - status="present" or "absent"
	   - date="YYYY-MM-DD"
	"""
	report = {}

	status = kwargs.get("status")
	date = kwargs.get("date")

	for student_id, details in attendance.items():
		name = details["name"]
		include = True
		if status == "present":
			include = date in details["present_days"] if date else bool(details["present_days"])
		elif status == "absent":
			include = date in details["absent_days"] if date else bool(details["absent_days"])
		if include:
			report[student_id] = details
	return report
print("Full Report:", get_report())
print("***********************************")
print("Present Students:", get_report(status="present"))
print("***********************************")
print("Absent on 2025-08-29:", get_report(status="absent", date="2025-08-29"))
print("***********************************")


