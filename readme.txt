 Electricity Consumption Analysis using Machine Learning

 📌 Project Title
Seasonal and Area-wise Machine Learning Analysis of Electricity Consumption in Agriculture  
(Evidence from TGSPDCL – 2024–25)

 📖 Overview
This project analyzes agricultural electricity consumption patterns in Telangana using
statistical techniques and machine learning models. The objective is to identify key
determinants of electricity usage and develop accurate area-wise predictive models.

 📊 Dataset
- Source: Telangana State Southern Power Distribution Company Limited (TGSPDCL)
- Records: 22,953 (after cleaning)
- Period: April 2024 – March 2025
- Features include:
  - Connected load
  - Total services
  - Billed services
  - Administrative area (Circle)
  - Agricultural season

 🧪 Methodology
1. Data Cleaning & Preprocessing
2. Exploratory Data Analysis (EDA)
3. Statistical Analysis using ANOVA
4. Machine Learning Models:
   - Linear Regression
   - KNN
   - SVR
   - Decision Tree
   - Random Forest

 🏆 Results
- Random Forest Regressor performed best
- R² Score: ~0.7166
- MSE: 880,762
- Area-wise (Circle) factors were statistically more significant than seasonal factors

 🧠 Key Insights
- Agricultural electricity consumption is highly non-linear
- Location-specific modeling is critical for accurate forecasting
- Ensemble models outperform linear and distance-based approaches

 🚀 Future Work
- Integrate weather and groundwater data
- Apply XGBoost and LSTM models
- Real-time load forecasting dashboard (Streamlit)

 🛠️ Technologies Used
- Python
- Pandas, NumPy
- Scikit-learn
- Matplotlib, Seaborn
- Jupyter Notebook

 👨‍🎓 Authors
- Shiva Kumar  
- U. Divya  
- N. Likhith  
- K. Keerthana  

 📜 License
This project is for academic and research purposes.
