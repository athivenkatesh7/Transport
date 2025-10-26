import pandas as pd
from sklearn.ensemble import RandomForestRegressor
import pickle
import os

def load_and_preprocess_data():
    try:
        df = pd.read_csv("data/Day_Scholer_List_2025_26.csv")
        df['Bus_No'] = df['Bus_No'].astype(int)
        df['Day_Code'] = df['Day'].astype('category').cat.codes
        if 'Count' not in df.columns:
            df['Count'] = 1
        return df
    except Exception as e:
        print(f"Error loading data: {e}")
        return pd.DataFrame({'Bus_No':[1,2,1,2],'Day':['Monday','Monday','Tuesday','Tuesday'],'Count':[25,30,28,32]})

def train_model():
    df = load_and_preprocess_data()
    aggregated = df.groupby(['Day_Code','Bus_No']).agg({'Count':'sum'}).reset_index()
    X = aggregated[['Day_Code','Bus_No']]
    y = aggregated['Count']
    model = RandomForestRegressor(n_estimators=100, random_state=42)
    model.fit(X,y)
    with open("model.pkl","wb") as f:
        pickle.dump(model,f)
    print("✅ Model trained successfully!")

def predict_demand(day,bus_no):
    try:
        with open("model.pkl","rb") as f:
            model = pickle.load(f)
        days = ['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday']
        day_code = days.index(day) if day in days else 0
        pred = model.predict([[day_code,bus_no]])
        return max(1,int(pred[0]))
    except Exception as e:
        print(f"Prediction error: {e}")
        return 25