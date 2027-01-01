import csv

with open("data/students.csv", "r", newline="") as file:
    csv_reader = csv.DictReader(file)

    study_hours = []
    attendance = []
    previous_marks = []
    result = []
    gs_study_hours = []
    ps_study_hours = []

    for data in csv_reader:
        study_hours.append(float(data["study_hours"]))
        attendance.append(int(data["attendance"]))
        previous_marks.append(int(data["previous_marks"]))
        result.append(data["result"])

        if(data["result"]) == "good":
                gs_study_hours.append(float(data["study_hours"]))
        else:
            ps_study_hours.append(float(data["study_hours"]))

    total_students = len(study_hours)
    avg_study_hours = sum(study_hours)/total_students
    avg_attendance = sum(attendance)/total_students
    avg_previous_marks = sum(previous_marks)/total_students
    max_previous_marks = max(previous_marks)
    min_previous_marks = min(previous_marks)
    avg_gs_study_hours = sum(gs_study_hours)/len(gs_study_hours)
    avg_ps_study_hours = sum(ps_study_hours)/len(ps_study_hours)

    print("========== STUDENT PERFORMANCE ANALYSIS ==========")
    print("\nTotal Students:",total_students,"\n")
    print("Overall Statistics:")
    print("Average Study Hours:",avg_study_hours)
    print("Average Attendance:",avg_attendance)
    print("Average Previous Marks:",avg_previous_marks)
    print("Highest Previous Marks:",max_previous_marks)
    print("Lowest Previous Marks:",min_previous_marks)
    print("\nPerformance Comparison:")
    print("Good Students:",len(gs_study_hours))
    print("Good Students Average Study Hours:",avg_gs_study_hours)
    print("\nPoor Students:",len(ps_study_hours))
    print("Poor Students Average Study Hours:",avg_ps_study_hours)
    print("\n===================================================")
