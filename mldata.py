import pandas as pd
from sklearn.preprocessing import StandardScaler,MinMaxScaler
from sklearn.model_selection import train_test_split

data = {
    'StudyHours':[1 ,2,3,4,5],
    'Testscore': [40 ,50,60,70,80],

}
df = pd.DataFrame(data)
#Standardscaler
Standard_Scaler = StandardScaler()
Standard_Scaled = Standard_Scaler.fit_transfram(df)
print("Standard scaler output:")
print(pd.DataFrame(Standard_Scaler, Columns=['StudyHours', 'Testscore']))
