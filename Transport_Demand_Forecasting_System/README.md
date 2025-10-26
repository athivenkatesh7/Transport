# Transport Demand Forecasting System

A Flask-based web application for predicting college bus demand using machine learning.

## Features
- 📊 Dashboard with bus usage statistics
- 🔮 Demand forecasting by day and bus number
- 🤖 Machine learning model (Random Forest)
- 🎨 Modern responsive UI
- 📱 REST API endpoints

## Installation
1. Place your CSV in `data/Day_Scholer_List_2025_26.csv`.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Train the model:
   ```bash
   python model.py
   ```
4. Run the application:
   ```bash
   python app.py
   ```
5. Open [http://127.0.0.1:5000](http://127.0.0.1:5000) in your browser