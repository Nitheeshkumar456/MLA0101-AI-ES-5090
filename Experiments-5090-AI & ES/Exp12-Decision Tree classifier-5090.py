from sklearn.tree import DecisionTreeClassifier

X = [[25,50000],[35,65000],[45,80000],[20,30000],[30,60000]]
y = [0,1,1,0,1]

model = DecisionTreeClassifier()
model.fit(X,y)

prediction = model.predict([[28,55000]])

print("Prediction:", prediction[0])
