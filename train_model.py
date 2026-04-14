import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import pickle

data = {
    'amount':[1000,2000,3000,4000,5000],
    'oldbalanceOrg':[5000,6000,7000,8000,9000],
    'newbalanceOrig':[4000,5000,6000,7000,8000],
    'oldbalanceDest':[1000,2000,3000,4000,5000],
    'newbalanceDest':[2000,3000,4000,5000,6000],
    'isFraud':[0,0,1,0,1]
}

df = pd.DataFrame(data)
X = df.drop('isFraud', axis=1)
y = df['isFraud']

model = RandomForestClassifier()
model.fit(X, y)

pickle.dump(model, open('model.pkl','wb'))
print("Model created")