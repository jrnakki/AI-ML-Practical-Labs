import csv

with open("data/students.csv", "r", newline="") as file:
    csv_reader = csv.DictReader(file)

    student_ids = []
    total_rec = 0
    good_students = 0
    poor_students = 0
    result = False
    for data in csv_reader:
        total_rec += 1
        student_ids.append(int(data["student_id"]))
        unique_ids = len(set(student_ids))
        if (data["result"]) == "good":
            good_students += 1
        else:
            poor_students += 1

        study_hours = float(data["study_hours"])
        attendance = int(data["attendance"])
        previous_marks = int(data["previous_marks"])

        if (0 <= study_hours <= 10 and 30 <= attendance <= 100 and 0 <= previous_marks <= 100):
            result = True

    
    print("Total records :",total_rec)
    print("Unique ID's :",unique_ids)
    print("Good students :",good_students)
    print("Poor students :",poor_students)
    print("Values within allowed ranges :",result)
    
