from flask import Flask, render_template, request, jsonify
from model import train_model, predict_demand, load_and_preprocess_data
import os

app = Flask(__name__)

# Initialize model at startup
if not os.path.exists("model.pkl"):
    print("🔄 Training model for first time use...")
    train_model()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/dashboard')
def dashboard():
    try:
        df = load_and_preprocess_data()
        bus_summary = df.groupby('Bus_No').agg({'Count':'sum','Day':'nunique'}).reset_index()
        bus_summary.columns = ['Bus_No','Total_Students','Days_Operated']
        day_summary = df.groupby('Day').agg({'Count':'sum'}).reset_index()
        return render_template('dashboard.html', 
                             bus_table=bus_summary.to_html(classes='table table-striped', index=False),
                             day_table=day_summary.to_html(classes='table table-striped', index=False))
    except Exception as e:
        return f"Error loading dashboard: {e}"

@app.route('/forecast', methods=['GET','POST'])
def forecast():
    prediction = None
    if request.method == 'POST':
        day = request.form['day']
        bus_no = int(request.form['bus_no'])
        prediction = predict_demand(day, bus_no)
    return render_template('forecast.html', prediction=prediction)

@app.route('/api/forecast/<day>/<int:bus_no>')
def api_forecast(day, bus_no):
    prediction = predict_demand(day, bus_no)
    return jsonify({'day':day,'bus_no':bus_no,'predicted_demand':prediction})

if __name__ == "__main__":
    app.run(debug=True)
