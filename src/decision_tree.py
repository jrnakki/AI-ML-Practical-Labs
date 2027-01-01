import csv

def load_dataset(filename):
    dataset = []
    with open(filename, "r", newline="")as file:
        csv_reader  = csv.DictReader(file)

        for data in csv_reader:
            dataset.append(data)

    return dataset

def prepare_dataset(students):
    X = []
    Y = []

    for data in students:

        X.append([float(data["study_hours"]),int(data["attendance"]),int(data["previous_marks"])])
        Y.append(data["result"])

    return X,Y

students = load_dataset("Activity_1_AI_Data_Science/data/students.csv")
print("Total students:", len(students))
print("First student:", students[0])

X, Y = prepare_dataset(students)

print("Total features:", len(X))
print("Total labels:", len(Y))
print("First feature:", X[0])
print("First label:", Y[0])
