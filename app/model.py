import pandas as pd 
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error,r2_score
import joblib

df=pd.read_csv("cardekho_data (1).csv")
print(df.head(2))
print(df.duplicated().sum())
df=df.drop_duplicates().reset_index(drop=True)
print(df.duplicated().sum())
print(df.isnull().sum())
print(df.columns)

categorical_cols=['Car_Name','Fuel_Type','Seller_Type','Transmission']
df=pd.get_dummies(df,columns=categorical_cols,drop_first=True,dtype=int)
print(df)
print(df.columns)
print(df.info())

X=df.drop("Selling_Price",axis=1)
y=df["Selling_Price"]

X_train,X_test,y_train,y_test=train_test_split(X,y,test_size=0.25,random_state=42)
model=LinearRegression()
model.fit(X_train,y_train)
y_pred=model.predict(X_test)

print("mean_squared_error:",mean_squared_error(y_test,y_pred))
print("r2_score:",r2_score(y_test,y_pred))

joblib.dump(model,"lr_model.joblib")
joblib.dump(list(X.columns),"features.joblib")
