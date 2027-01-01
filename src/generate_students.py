import csv 
import random

with open("data/students.csv", "w", newline="") as file:
    csv_writer = csv.writer(file)

    csv_writer.writerow(["student_id", "study_hours", "attendance", "previous_marks", "result"])
    for i in range(101, 201):
        student_id = i
        study_hours = random.uniform(0, 10)
        attendance = random.randint(30,100)
        previous_marks = random.randint(0,100)

        score = (study_hours * 10 * 0.4) + (attendance * 0.3) + (previous_marks * 0.3)
        if score >= 60:
            result = "good"
        else:
            result = "poor"

        csv_writer.writerow([student_id, study_hours, attendance, previous_marks, result])
