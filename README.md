# 🎬 Movie Success Predictor - Blockbuster AI

A machine learning application that predicts whether a movie will be a blockbuster based on budget allocation and screen saturation. Built with FastAPI for the AI backend and Streamlit for the interactive user interface.

## Features

- 🤖 **ML-Powered Predictions**: Logistic regression model trained on movie data
- 📊 **Box Office Analysis**: Predicts blockbuster potential based on:
  - Movie budget (in Crores ₹)
  - Screen count (theater saturation)
- 🎯 **Real-time Predictions**: Get instant hit probability percentages
- 💡 **AI Insights**: Actionable insights about movie success factors
- 🎨 **Interactive UI**: User-friendly Streamlit interface

## Project Architecture

```
movies_predection/
├── movie_api.py        # FastAPI backend with ML model
├── movie_ui.py         # Streamlit frontend UI
└── README.md          # This file
```

## Installation

### Prerequisites
- Python 3.8+
- pip package manager

### Required Libraries

Install all dependencies:

```bash
pip install fastapi uvicorn scikit-learn pandas streamlit requests
```

**Individual packages:**
- `fastapi` - Web framework for the API
- `uvicorn` - ASGI server
- `scikit-learn` - Machine learning library
- `pandas` - Data manipulation
- `streamlit` - Interactive UI framework
- `requests` - HTTP client for UI-API communication

## Running the Application

### Step 1: Start the FastAPI Backend

```bash
python movie_api.py
```

The API will start at: `http://127.0.0.1:8000`

### Step 2: Start the Streamlit Frontend (in another terminal)

```bash
streamlit run movie_ui.py
```

The UI will open at: `http://localhost:8501`

## API Endpoints

### Predict Movie Success

**Endpoint:** `GET /predict_movie`

**Parameters:**
- `name` (string): Movie title
- `budget` (float): Budget in Crores ₹
- `screens` (float): Screen count in thousands

**Response:**
```json
{
  "movie_name": "Movie Title",
  "status": "🏆 BLOCKBUSTER or 🍿 AVERAGE / FLOP",
  "hit_probability": "85.50%",
  "insight": "Bahubali-level success requires high screen saturation!"
}
```

**Example:**
```
http://127.0.0.1:8000/predict_movie?name=Bahubali3&budget=180&screens=4000
```

## Training Data

The ML model is trained on the following movie data:

| Movie Name | Budget (₹Cr) | Screens (K) | Result |
|-----------|-------------|-----------|--------|
| Small Indie | 5 | 500 | Average |
| Bahubali 1 | 180 | 4000 | Blockbuster |
| Dangal | 70 | 5000 | Blockbuster |
| Budget Flop | 100 | 1000 | Average |
| KGF 2 | 100 | 10000 | Blockbuster |
| Regional Hit | 15 | 1200 | Average |

## Key Insights

- **Screen Saturation Matters**: High screen count is crucial for blockbuster success
- **Budget Alone Isn't Enough**: Strategic distribution (screens) is equally important
- **Bahubali Strategy**: The model recognizes that massive budgets paired with massive screen counts lead to blockbuster hits

## Usage Example

1. Open the Streamlit UI (http://localhost:8501)
2. Enter movie details in the sidebar:
   - Movie Title
   - Budget (in Crores ₹)
   - Screen Count (in thousands)
3. Click "Analyze Box Office Potential"
4. View the prediction and insights

## Error Handling

If you see the error: *"Ensure the FastAPI 'Brain' is running in Terminal 1!"*

**Solution:** Make sure `movie_api.py` is running before using the UI.

---

**Created with ❤️ for Bollywood enthusiasts and data science lovers**