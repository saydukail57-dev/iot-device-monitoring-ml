import random
import time
import pandas as pd
from sklearn.tree import DecisionTreeClassifier

# training data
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

while True:
    temp = random.randint(20,100)
    vib = random.randint(0,10)

    pred = model.predict([[temp,vib]])

    print("Temp:", temp, " Vib:", vib, " Failure:", pred[0])

    time.sleep(2)
