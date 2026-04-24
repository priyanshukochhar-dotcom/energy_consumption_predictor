import numpy as np
from fastapi import FastAPI, Form
from fastapi.responses import HTMLResponse
import joblib

app = FastAPI()

model = joblib.load("model.pkl")

@app.get("/", response_class=HTMLResponse)
def home():
    with open("index.html", "r", encoding="utf-8") as f:
        return f.read()

@app.post("/predict", response_class=HTMLResponse)
def predict(avg_temp: float = Form(...),
            avg_humidity: float = Form(...),
            Windspeed: float = Form(...),
            Visibility: float = Form(...)):

    result = model.predict([[avg_temp, avg_humidity, Windspeed, Visibility]])
    prediction = round(float(result[0]), 2)

    return f"""
    <html>
    <head>
        <title>Prediction Result</title>
        <style>
            body {{
                font-family: Arial;
                background: linear-gradient(135deg, #74ebd5, #ACB6E5);
                text-align: center;
                padding-top: 100px;
            }}
            .card {{
                background: white;
                padding: 40px;
                border-radius: 15px;
                display: inline-block;
                box-shadow: 0 10px 25px rgba(0,0,0,0.2);
            }}
            h2 {{
                color: #333;
            }}
            .result {{
                font-size: 28px;
                color: green;
                font-weight: bold;
            }}
            a {{
                display: inline-block;
                margin-top: 20px;
                text-decoration: none;
                background: #007BFF;
                color: white;
                padding: 10px 20px;
                border-radius: 8px;
            }}
        </style>
    </head>
    <body>
        <div class="card">
            <h2>⚡ Predicted Energy Consumption</h2>
            <div class="result">{prediction} kWh</div>
            <p>(Kilowatt-hour - unit of electricity)</p>
            <a href="/">🔙 Predict Again</a>
        </div>
    </body>
    </html>
    """
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=port)