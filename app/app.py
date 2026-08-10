import streamlit as st
import requests 
import pandas as pd
from io import StringIO

st.set_page_config(
    page_title="Car Price Prediction",
    page_icon='🚗',
    layout='centered')
st.title("🚗 Car Price Prediction")
st.write("Welcome To The Car Price Prediction Program.Please Give Your Input To Get Prediction")
prediction=st.radio("Prediction Type",['single prediction',"multiple predictions"])
if prediction == "single prediction":
    car_name=st.text_input("Car Name",placeholder="ciaz")
    year=st.number_input("Year",min_value=2000,max_value=2025,value=2018,step=1)
    present_price=st.number_input('Present Price',min_value=50000,max_value=800000)
    kms_driven=st.number_input('Kms_Driven',min_value=0,max_value=50000)
    fuel_type=st.selectbox('Fuel Type',["petrol","diesel"])
    seller_type=st.selectbox('Seller Type',['dealer','individual'])
    transmission=st.selectbox('Transmission',['automatic','manual'])
    owner=st.number_input('Owner',min_value=1,max_value=5)

    if st.button("Make Single Prediction",use_container_width=True):
        if not car_name.strip():
            st.warning("Please enter Car Name--")
        data={
        'Car_Name':car_name,
        'Year':year,
        'Present_Price':present_price,
        'Kms_Driven':kms_driven,
        'Fuel_Type':fuel_type,
        'Seller_Type':seller_type,
        'Transmission':transmission,
        'Owner':owner
        }
        try:
            response=requests.post(
            'http://127.0.0.1:8000/predict',
            json=data,
            timeout=10
            )
            if response.status_code==200:
                result=response.json()
                price=result['price_prediction']
                st.success("Program Executed Successfully")
                st.metric(
                label="Selling price of the Car is:",
                value=f'Rs.{price:,.0f}'
                )
            else:
                st.error(response.status_code)
                st.warning(response.text)

    
        except requests.exceptions.ConnectionError:
            st.error("Connection Error Has Occured.Please Try Again Later..")
        except requests.exceptions.Timeout:
            st.error("The request took too long.Please try again")
        except Exception as e:
            st.error(f"An error has occured{str(e)}")
else:
    st.header("🚗 Welcome to Car Price Prediction")
    st.write("Please Upload A CSV File To Get Predictions")
    file_uploader=st.file_uploader("Upload CSV File",type=['CSV'])
    if  file_uploader is not None:
        read_file=pd.read_csv(file_uploader)
        st.dataframe(read_file)
        if st.button("Make Prediction"):
            try:
                files={
                    'file':(file_uploader.name,
                        file_uploader.getvalue(),
                        "text/csv")
                    }
                response=requests.post(
                'http://127.0.0.1:8000/predict_file',
                files=files,timeout=30
                )
                if response.status_code==200:
                    st.success("Program Executed Successfully🎉👍")
                    data=response.text
                    result_df=pd.read_csv(StringIO(data))
                    st.dataframe(result_df)
                    prediction_csv=result_df.to_csv(index=False)
                    st.download_button("🔺Download CSV file",data=prediction_csv,file_name="Car Price Prediction.csv",mime="text/csv")
                    
                else:
                    st.write("An error has occured")
                    st.error(response.status_code)
            except requests.exceptions.Timeout:
                st.error("The request took too long.Please try again")
            except requests.exceptions.RequestException as e:
                st.error(f"Request error has occured.{str(e)}Please try again!")

        
                