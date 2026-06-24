# Solubility Predictor

A web app that predicts the aqueous solubility of a molecule from its SMILES string, using a Random Forest model trained on the ESOL dataset.

## Requirements

- Python 3.11
- Node.js

## Setup

### Backend

```bash
cd backend
/opt/homebrew/bin/python3.11 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

The backend runs on `http://localhost:5000`.

> **Note:** The model file (`model.pkl`) is not included in the repo due to its size. Run `python train.py` to generate it before starting the app.

### Frontend

```bash
cd frontend
npm install
npm start
```

The frontend runs on `http://localhost:3000`.
