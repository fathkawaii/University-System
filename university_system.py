import pandas as pd

# Object-Oriented Programming
class Student:
    def __init__(self, name, student_id, courses, grades):
        self.name = name
        self.student_id = student_id
        self.courses = courses
        self.grades = grades

    def average_grade(self):
        return sum(self.grades) / len(self.grades)

    def predict_performance(self):
        avg = self.average_grade()
        if avg >= 80:
            return "Excellent"
        elif avg >= 60:
            return "Good"
        elif avg >= 50:
            return "Average"
        else:
            return "Poor"


# Create student objects
students = [
    Student("Ali", "S001", ["Math", "AI", "DB"], [85, 78, 90]),
    Student("Aisyah", "S002", ["Math", "AI", "DB"], [60, 65, 58]),
    Student("John", "S003", ["Math", "AI", "DB"], [45, 50, 40])
]

# Functional Programming (map & lambda)
student_data = list(map(lambda s: {
    "Name": s.name,
    "ID": s.student_id,
    "Average": s.average_grade(),
    "Performance": s.predict_performance()
}, students))

# Use pandas for data analysis
df = pd.DataFrame(student_data)

print("Student Performance Report")
print(df)

# Functional Programming (filter)
high_performers = list(filter(lambda s: s.average_grade() >= 80, students))
print("\nHigh Performing Students:")
for s in high_performers:
    print(s.name)
