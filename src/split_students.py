import csv 
import random

with open("data/students.csv", "r", newline="") as file:
    csv_reader = csv.DictReader(file)

    X = []
    Y = []
    Y_encoded = []
    for data in csv_reader:
        study_hours = float(data["study_hours"])
        attendance = int(data["attendance"])
        previous_marks = int(data["previous_marks"])
        result = data["result"]

        X.append([study_hours, attendance, previous_marks])
        Y.append(result)

    total_students = len(X)
    No_of_features = len(X[0])

    good = 0
    poor = 0
    for data in Y:
        if data == "good":
            Y_encoded.append(1)
            good += 1
        else:
            Y_encoded.append(0)
            poor += 1

    combined = list(zip(X, Y_encoded))
    random.shuffle(combined)

    X, Y_encoded = zip(*combined)
    X = list(X)
    Y_encoded = list(Y_encoded)

    X_train = []
    Y_train = []
    X_test = []
    Y_test = []
    for i in range(len(X)):
        if i<80:
            X_train.append(X[i])
        else:
            X_test.append(X[i])

    for i in range(len(Y_encoded)):
        if i<80:
            Y_train.append(Y_encoded[i])
        else:
            Y_test.append(Y_encoded[i])

    print("X_train:", len(X_train))
    print("X_test:", len(X_test))
    print("\nY_train:", len(Y_train))
    print("Y_test:", len(Y_test))
    
    print("\nTraining match:", len(X_train) == len(Y_train))
    print("\nTesting match:", len(X_test) == len(Y_test))    
