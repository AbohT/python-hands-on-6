"""
Task: School Attendance Tracker

Write a function check_attendance(students, present_list) that takes:
students: a list of all student names
present_list: a list of students who are present today
Return a dictionary with students as keys and "Present" or "Absent" as values

students = ["John", "Mary", "Peter", "Alice"]
present_list = ["John", "Alice"]
print(check_attendance(students, present_list))
Expected Output:

{'John': 'Present', 'Mary': 'Absent', 'Peter': 'Absent', 'Alice': 'Present'}

"""

def check_attendance(students, present_list):
    attendance = {}
    for student in students:
        if student in present_list:
            attendance[student] = "Present"
        else:
            attendance[student] = "Absent"
    return attendance


# Example usage
students = ["John", "Mary", "Peter", "Alice"]
present_list = ["John", "Alice"]
print(check_attendance(students, present_list))

#Method 2
def check_attendance(students, present_list):
    return {student: "Present" if student in present_list else "Absent" for student in students}


# Example usage
students = ["John", "Mary", "Peter", "Alice"]
present_list = ["John", "Alice"]
print(check_attendance(students, present_list))
