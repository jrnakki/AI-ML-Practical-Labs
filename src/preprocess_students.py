import csv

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

    print("Total samples:",total_students)
    print("Number of features:",No_of_features)    
    print("Feature names: study_hours, attendance, previous_marks")    
    print("\nTarget labels:")    
    print("Good:",good)    
    print("Poor:",poor)    
    print("\nEncoded labels:")    
    print("1 = good")    
    print("0 = poor")    
    print("\nX and Y match:", len(X) == len(Y) == len(Y_encoded))
