from sklearn.linear_model import LinearRegression
X = [[1], [2],[3],[4], [5],]
Y =[ 30, 40,50,60,70,]
model = LinearRegression()
model.fit( X ,Y)
hours =float(input("Enter how many hours you studies="))
predicted_marks =model.predict([[hours]])
print(f"Based on your hours {hours} you may score  around {predicted_marks}")