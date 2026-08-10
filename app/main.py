from pydantic import BaseModel,Field
import joblib
from pathlib import Path
from typing import Dict
from enum import Enum
import pandas as pd 
from fastapi import FastAPI,HTTPException,UploadFile,File
from fastapi.responses import StreamingResponse
import io


BASE_DIR=Path(__file__).resolve().parent
model_path=BASE_DIR/'lr_model.joblib'
features_path=BASE_DIR/'features.joblib'
model=None
features=None

def load_artifacts():
    global model,features
    if model is None:
        model=joblib.load(model_path)
    if features is None:
        features=joblib.load(features_path)
print(model)

class fuel_type(str,Enum):
    Petrol="petrol"
    Diesel="diesel"

class seller_type(str,Enum):
    Dealer='dealer'
    Individual="individual"

class transmission(str,Enum):
    Automatic="automatic"
    Manual="manual"


class Data_structure(BaseModel):
    Car_Name:str=Field(...,example="ciaz,wagon etc..")
    Year:int=Field(...,example="2010,2015 etc..")
    Present_Price:float=Field(...,example="200000.0,300000.0 etc..")
    Kms_Driven:int=Field(...,example="25000,30000 etc..")
    Fuel_Type:fuel_type
    Seller_Type:seller_type
    Transmission:transmission
    Owner:int=Field(...,example="1,2 etc..")

class response_prediction(BaseModel):
   price_prediction:float

    


def preprocess(payload:Dict):
    df=pd.DataFrame([payload])
    categorical_cols=['Car_Name','Fuel_Type','Seller_Type','Transmission']
    df_encoded=pd.get_dummies(df,columns=categorical_cols,drop_first=True,dtype=int)
    for cols in features:
        if cols not in df_encoded.columns:
            df_encoded[cols]=0
    df_encoded=df_encoded[features]
    return df_encoded

def get_prediction(payload:Dict):
    load_artifacts()
    X=preprocess(payload)
    y_pred=model.predict(X)[0]
    return float(y_pred)

app=FastAPI(title="Car Price Prediction",version='2.3')
@app.get("/health")
def test():
    return {"message":"The program is running successfilly.Ready to Predict"}

@app.post("/predict",response_model=response_prediction)
def predict_price(features:Data_structure):
    price=get_prediction(features.model_dump())
    
    
    return response_prediction(price_prediction=price)
model=joblib.load("lr_model.joblib")
features=joblib.load('features.joblib')

@app.post("/predict_file")
async def predict_file(file:UploadFile=File(...)):
    model=joblib.load("lr_model.joblib")
    features=joblib.load('features.joblib')

    if not file.filename.endswith(".csv"):
        raise HTTPException(
           status_code=400,
           detail="Please upload a csv file only"
        )
    contents=await file.read()
    df=pd.read_csv(io.BytesIO(contents))

    categorical_cols=['Car_Name','Fuel_Type','Seller_Type','Transmission']
    df_encoded=pd.get_dummies(df,columns=categorical_cols,drop_first=True,dtype=int)
    for cols in features:
        if cols not in df_encoded.columns:
            df_encoded[cols]=0
    df_encoded=df_encoded[features]
    
    if len(df)==0:
        raise HTTPException(
            status_code=404,
            detail="No information to proceed"
        )
    try:
        df["Selling_Price"]=model.predict(df_encoded)
        df["Selling_Price"] = df["Selling_Price"].apply(
        lambda x: f"₹{x * 100000:,.0f}")
        
        
        output=df.to_csv(index=False)

        return StreamingResponse(
            io.StringIO(output),
            media_type="csv",
            headers={"Content-Disposition":"Attachment;Prediction.csv"}
        )
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error has occured:{str(e)}"
        )
        
        

