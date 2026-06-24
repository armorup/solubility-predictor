import pandas as pd
import joblib
from sklearn.ensemble import RandomForestRegressor
from model import featurize

# Load the dataset
df1 = pd.read_csv("data/esol.csv")
df2 = pd.read_csv("data/esol2.csv")
df3 = pd.read_csv("data/esol3.csv")

df = pd.concat([df1, df2, df3], ignore_index=True)
df = df[["SMILES", "measured log(solubility:mol/L)"]]
df = df.drop_duplicates()

X = []
y = []

for _, row in df.iterrows():
    smiles = row["SMILES"]
    sol = row["measured log(solubility:mol/L)"]
    features = featurize(smiles)
    if features is not None:
        X.append(features)
        y.append(sol)
    else:
        continue

# Train the model
model = RandomForestRegressor(n_estimators=500, random_state=42, max_depth=15)
model.fit(X, y)

# Save model weights
joblib.dump(model, "model.pkl")

print("Model trained and saved as model.pkl")