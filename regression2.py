from sklearn.neighbors import KNeighborsClassifier

# Sample training data (Weight in gram, Size in cm)
X = [
    [250, 7.5],
    [300, 8.5],
    [400, 9.0],
    [350, 8.8],
    [200, 7.0]
]

# Labels (e.g., 1 = PASS, 0 = FAIL)
y = [1, 1, 1, 1, 0]

# Initialize KNN model
model = KNeighborsClassifier(n_neighbors=3)
model.fit(X, y)

# Take user input
weight = float(input("Enter the Weight in gram: "))
size = float(input("Enter the size in cm: "))

# Predict
prediction = model.predict([[weight, size]])[0]

# Output result
if prediction == 1:
    print(f"Based on Weight ({weight}g) and Size ({size}cm), you are likely to PASS")
else:
    print(f"Based on Weight ({weight}g) and Size ({size}cm), you are likely to FAIL")
