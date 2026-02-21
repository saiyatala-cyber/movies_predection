from fastapi import FastAPI
import pandas as pd
from sklearn.linear_model import LogisticRegression
import uvicorn

app = FastAPI(title="Blockbuster Predictor AI")

# 1. Training Data (Budget in Crores, Screens in Thousands)
# Including "Bahubali" style high-budget/high-screen logic
data = {
    'Movie_Name': ['Small Indie', 'Bahubali 1', 'Dangal', 'Budget Flop', 'KGF 2', 'Regional Hit'],
    'Budget_Cr': [5, 180, 70, 100, 100, 15],
    'Screens': [500, 4000, 5000, 1000, 10000, 1200],
    'Is_Blockbuster': [0, 1, 1, 0, 1, 0] 
}
df = pd.DataFrame(data)

# 2. Train the Model
X = df[['Budget_Cr', 'Screens']]
y = df['Is_Blockbuster']
model = LogisticRegression()
model.fit(X, y)

@app.get("/predict_movie")
def predict_movie(name: str, budget: float, screens: float):
    # ML Prediction
    features = [[budget, screens]]
    prediction = model.predict(features)[0]
    probability = model.predict_proba(features)[0][1]
    
    result = "🏆 BLOCKBUSTER" if prediction == 1 else "🍿 AVERAGE / FLOP"
    
    return {
        "movie_name": name,
        "status": result,
        "hit_probability": f"{probability:.2%}",
        "insight": "Bahubali-level success requires high screen saturation!"
    }

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)