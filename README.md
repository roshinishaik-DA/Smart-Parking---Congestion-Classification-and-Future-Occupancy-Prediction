# 🚗 Smart Parking – Congestion Classification and Future Occupancy Prediction

## 📌 Project Overview

Finding an available parking space is a common problem in busy areas. Drivers often spend unnecessary time searching for parking, which increases traffic congestion and fuel consumption.

The **Smart Parking Prediction System** uses Machine Learning to predict future parking congestion and occupancy levels based on historical parking data.

This project provides two predictions:

1. **Congestion Classification:** Predicts whether the next recorded parking observation will have Low, Medium, or High congestion.
2. **Future Occupancy Prediction:** Predicts the future parking occupancy percentage.

## 🎯 Project Objectives

- Analyze historical parking occupancy data.
- Identify parking usage patterns.
- Predict future parking congestion levels.
- Estimate future parking occupancy percentage.
- Develop a user-friendly web application using Streamlit.

## 📂 Dataset Information

The dataset contains historical parking information from 30 parking facilities.

**Dataset columns:**

| Column | Description |
|---|---|
| SystemCodeNumber | Parking facility ID |
| Capacity | Total parking capacity |
| Occupancy | Currently occupied spaces |
| LastUpdated | Date and time of the record |

**Dataset size:**
- Original records: 35,717
- Records after duplicate removal: 35,501
- Parking facilities: 30

## ⚙️ Project Workflow

1. Business Understanding
2. Data Collection
3. Exploratory Data Analysis (EDA)
4. Data Cleaning and Preprocessing
5. Feature Engineering
6. Target Variable Creation
7. Chronological Train-Test Split
8. Model Building
9. Model Evaluation
10. Hyperparameter Tuning
11. Model Saving
12. Streamlit Deployment

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- XGBoost
- Joblib
- Streamlit

## 🔧 Feature Engineering

The following features were created from the original dataset:

- Occupancy_Pct
- Available_Spaces
- Hour
- Day
- Month
- DayOfWeek
- IsWeekend

The parking facility ID was also used as a categorical feature.

## 🎯 Target Variables

### 1. Congestion Classification

Congestion levels were defined using occupancy percentage:

| Occupancy Percentage | Congestion Level |
|---|---|
| Below 50% | Low |
| 50% to below 80% | Medium |
| 80% and above | High |

### 2. Future Occupancy Prediction

The next recorded occupancy percentage for each parking facility was used as the regression target.

## 🤖 Machine Learning Algorithms

### Classification Algorithms

- Logistic Regression
- Decision Tree Classifier
- Random Forest Classifier
- XGBoost Classifier

**Best Model:** Tuned Random Forest Classifier

### Regression Algorithms

- Linear Regression
- Decision Tree Regressor
- Random Forest Regressor
- XGBoost Regressor

**Best Model:** Tuned Random Forest Regressor

## 📊 Model Performance

### Classification Results

| Model | Test Accuracy |
|---|---:|
| Logistic Regression | 91.23% |
| Decision Tree | 91.64% |
| Random Forest | 94.04% |
| XGBoost | 93.77% |
| Tuned Random Forest | **94.22%** |

### Regression Results

| Model | MAE | RMSE | R² Score |
|---|---:|---:|---:|
| Linear Regression | 4.27 | 7.94 | 0.9151 |
| Decision Tree | 3.33 | 7.15 | 0.9312 |
| Random Forest | 2.73 | 5.54 | 0.9587 |
| XGBoost | 3.06 | 5.85 | 0.9540 |
| Tuned Random Forest | 2.74 | 5.55 | 0.9585 |

## 🌐 Streamlit Web Application

The project is deployed using Streamlit.

**Live Application:**  
https://smart-parking-prediction.streamlit.app/

Users can:
- Select a parking facility.
- Enter total parking capacity.
- Enter currently occupied spaces.
- Select a date and time.
- Predict congestion level.
- Estimate future occupancy percentage.

## 📁 Project Structure

```text
Smart-Parking/
│
├── dataset/
│
├── Smart_Parking_Deployement/
│   ├── app.py
│   ├── parking_facilities.pkl
│   ├── parking_prediction_models.pkl
│   └── requirements.txt
│
├── Parking_Congestion.ipynb
│
└── README.md
```

## ▶️ How to Run the Project Locally

**Step 1: Clone the repository**

```bash
git clone https://github.com/roshinishaik-DA/Smart-Parking---Congestion-Classification-and-Future-Occupancy-Prediction.git
```

**Step 2: Navigate to the deployment folder**

```bash
cd Smart-Parking---Congestion-Classification-and-Future-Occupancy-Prediction/Smart_Parking_Deployement
```

**Step 3: Install dependencies**

```bash
pip install -r requirements.txt
```

**Step 4: Run the Streamlit application**

```bash
streamlit run app.py
```

## 📌 Key Learnings

- Data cleaning and preprocessing
- Exploratory Data Analysis
- Feature engineering
- Classification and regression
- Model evaluation
- Cross-validation and hyperparameter tuning
- Machine Learning model deployment using Streamlit

## ⚠️ Project Limitations

- Predictions are based on historical parking data.
- Future occupancy represents the next recorded observation, not a fixed time interval.
- Prediction reliability may vary when using dates outside the historical training period.

## 🚀 Future Enhancements

- Integrate real-time parking sensor data.
- Add interactive parking availability dashboards.
- Extend predictions to specific future time intervals.
- Integrate GPS-based parking facility discovery.
- Develop a mobile-friendly application.

## 👩‍💻 Author

**Shaik Roshini**

- GitHub: [rosinishaik-DA](https://github.com/roshinishaik-DA)
- Project Repository: [Smart Parking – Congestion Classification and Future Occupancy Prediction](https://github.com/roshinishaik-DA/Smart-Parking---Congestion-Classification-and-Future-Occupancy-Prediction)

---

⭐ If you find this project interesting, consider giving the repository a star!
