import pandas as pd
from sklearn.tree import DecisionTreeClassifier

# sample dataset
data = {
    "temperature": [30,40,50,60,70,80,90],
    "vibration": [1,2,3,4,5,6,7],
    "failure": [0,0,0,1,1,1,1]
}

df = pd.DataFrame(data)

X = df[["temperature","vibration"]]
y = df["failure"]

model = DecisionTreeClassifier()
model.fit(X,y)

# test prediction
print(model.predict([[75,6]]))
