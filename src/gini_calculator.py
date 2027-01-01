import csv

def calculate_gini(good, poor):
    total = good + poor
    p_good = good / total
    p_poor = poor / total

    gini = 1 - ((p_good*p_good) + (p_poor*p_poor))
    return gini

print(round(calculate_gini(10,0),2))
print(round(calculate_gini(5,5),2))
print(round(calculate_gini(8,2),2))
print(round(calculate_gini(7,3),2))

def split_dataset(X, Y, feature_index, threshold):
    X_left = []
    Y_left = []
    
    X_right = []
    Y_right = []

    for i in range (len(X)):
        if X[i][feature_index] <= threshold:
            X_left.append(X[i])
            Y_left.append(Y[i])
        else:
            X_right.append(X[i])
            Y_right.append(Y[i])

    return X_left,Y_left,X_right,Y_right

X = [[3, 60, 40],[7, 90, 80],[5, 70, 55]]

Y = [0, 1, 1]
print(split_dataset(X,Y,0,5))



