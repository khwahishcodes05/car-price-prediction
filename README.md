# 🚗 Car Price Prediction

A Machine Learning web application that predicts the selling price of a used car based on its features.

## 📌 About The Projects

This project uses a trained **Linear Regression model** to predict car prices.
The application provides two ways to get predictions:

* 🔹 **Single Prediction** — Enter car details manually.
* 🔹 **Multiple Predictions** — Upload a CSV file containing multiple car records.

The ML model is served through a **FastAPI backend**, while **Streamlit** is used to create the user interface.

## 🛠️ Technologies Used

* 🐍 Python
* 🤖 Machine Learning
* 📊 Pandas
* 🔢 NumPy
* ⚡ FastAPI
* 🎨 Streamlit
* 📦 Joblib
* 🌳 Linear Regression
* 📄 Pydantic
* 🔗 Requests

## 🧠 Machine Learning Model

The project uses Linear Regression model for predicting car prices.

The model was trained using features related to:

* Car Name
* Year
* Selling Price
* Kms Driven
* Fuel Type
* Seller Type
* Transmission
* Owner

The trained model and feature information are stored using `joblib`.

## 🏗️ Project Architecture

```text
User
  │
  ▼
Streamlit UI
  │
  ▼
FastAPI Backend
  │
  ▼
Preprocessing
  │
  ▼
Linear Regression Model
  │
  ▼
Predicted Car Price
```

## 📂 Project Structure

```text
Car-Price-Prediction/
│
├── app/
│   ├── main.py
│   └── ...
│
├── LR_model.joblib
├── features.joblib
├── streamlit_app.py
├── requirements.txt
├── .gitignore
└── README.md
```

> File names may vary depending on your project structure.

## ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/khwahishcodes05/Car-Price-Prediction.git
```

Move into the project directory:

```bash
cd Car-Price-Prediction
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

## 🚀 Running the Application

### 1. Start the FastAPI Server

```bash
uvicorn app.main:app --reload
```

The API will run locally at:

```text
http://127.0.0.1:8000
```

FastAPI documentation:

```text
http://127.0.0.1:8000/docs
```

### 2. Start Streamlit

Open another terminal and run:

```bash
streamlit run streamlit_app.py
```

The Streamlit interface will then open in your browser.

## 📊 Features

### 🔹 Single Prediction

Enter the required car information through the Streamlit interface and get the predicted selling price.

### 🔹 Multiple Predictions

Upload a CSV file containing multiple car records.

The application sends the uploaded data to the FastAPI backend and returns predictions for multiple cars.

## 🖥️ Project Demo

## 🖥️ Project Demo

### 🔹 Single Prediction

![Single Prediction](./app/single_prediction.png)

### 🔹 Multiple Predictions

![Multiple Predictions](./app/multi_prediction.png)
## 🔌 API Endpoints

### `GET /`

Checks whether the API is running.

### `POST /predict`

Accepts car information and returns the predicted price.

### `POST /predict_file`

Accepts a CSV file and generates predictions for multiple cars.

## 📈 Model Performance

The Linear Regression  model achieved approximately **80% R² score** during model evaluation.

> Model performance may vary depending on the dataset, preprocessing, and train-test split.

## 🔒 Environment & Security

Sensitive files, credentials, and unnecessary local files are excluded using `.gitignore`.

```text
__pycache__/
.env
.DS_Store
*.pyc
```

## 👩‍💻 Author

**Khwahish**

GitHub: `khwahishcodes05`

## ⭐ Future Improvements

* Improve model accuracy
* Add more car features
* Improve UI/UX
* Deploy the application online
* Add model performance visualizations
* Add prediction history

---


