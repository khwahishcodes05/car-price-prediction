# 🚗 Car Price Prediction

An end-to-end **Machine Learning application** that predicts used car prices using a **Linear Regression model**.

This project combines **FastAPI** for the backend API and **Streamlit** for the interactive user interface. It supports both single-car predictions and multiple predictions using CSV files.

## ✨ Features

* 🚗 Single car price prediction
* 📂 Multiple predictions using CSV upload
* 🤖 Linear Regression Machine Learning model
* ⚡ FastAPI backend
* 🎨 Streamlit user interface
* 📊 Display prediction results
* ⬇️ Download predictions as a CSV file
* ✅ Input and CSV validation
* 🛠️ API error handling

## 🏗️ Project Architecture

```text
User
  ↓
Streamlit UI
  ↓
FastAPI Backend
  ↓
Data Preprocessing
  ↓
Linear Regression Model
  ↓
Predicted Car Price
  ↓
Streamlit UI
```

### Multiple Predictions

```text
CSV File
   ↓
Streamlit
   ↓
FastAPI /predict_file
   ↓
Data Preprocessing
   ↓
Linear Regression Model
   ↓
Predictions
   ↓
Download CSV
```

## 🧰 Technologies Used

* **Python**
* **Pandas**
* **NumPy**
* **Scikit-learn**
* **Linear Regression**
* **FastAPI**
* **Pydantic**
* **Streamlit**
* **Requests**
* **Joblib**
* **Git & GitHub**

## 📋 Input Features

The model uses the following car-related features:

| Feature         | Description               |
| --------------- | ------------------------- |
| `Car_Name`      | Name of the car           |
| `Year`          | Manufacturing year        |
| `Present_Price` | Present price of the car  |
| `Kms_Driven`    | Kilometers driven         |
| `Fuel_Type`     | Fuel type                 |
| `Seller_Type`   | Seller type               |
| `Transmission`  | Transmission type         |
| `Owner`         | Number of previous owners |

## 🧠 Machine Learning Pipeline

```text
Raw Input
    ↓
Data Preprocessing
    ↓
Categorical Feature Encoding
    ↓
Feature Alignment
    ↓
Linear Regression Model
    ↓
Predicted Selling Price
```

## 🚀 How to Run

### 1. Clone the repository

```bash
git clone https://github.com/khwahishcodes05/car-price-prediction.git
cd car-price-prediction
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on macOS/Linux:

```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Start FastAPI

```bash
uvicorn app.main:app --reload
```

The FastAPI documentation can be accessed at:

```text
http://127.0.0.1:8000/docs
```

### 5. Start Streamlit

Open another terminal and run:

```bash
streamlit run app.py
```

## 🚗 Prediction Modes

### Single Prediction

Enter the details of a car through the Streamlit interface and get its predicted selling price.

### Multiple Predictions

Upload a CSV file containing multiple car records. The application sends the data to the FastAPI backend, generates predictions, and displays the results.

The results can be downloaded as:

```text
car_price_predictions.csv
```

## 📄 CSV Format

The uploaded CSV should contain the following columns:

```text
Car_Name
Year
Present_Price
Kms_Driven
Fuel_Type
Seller_Type
Transmission
Owner
```

## 🎯 Project Goals

This project was built to practice and demonstrate:

* Machine Learning
* Linear Regression
* Data preprocessing
* Categorical feature encoding
* FastAPI REST APIs
* Streamlit UI development
* API integration
* CSV file processing
* Batch predictions
* File downloads
* End-to-end ML application development

## 🔮 Future Improvements

* Improve model performance
* Add model evaluation metrics
* Improve UI/UX
* Add prediction history
* Add automated testing
* Dockerize the application
* Deploy the application online

## 👩‍💻 Author

**Khwahish**

GitHub: https://github.com/khwahishcodes05

This project is part of my journey toward becoming an **AI Engineer**. 🚀
