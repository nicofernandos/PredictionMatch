import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
import joblib
import os

# 1. Baca dataset
df = pd.read_csv('data/matches.csv')
df['result'] = df['FTR'].map({'H': 'HomeWin', 'A': 'AwayWin', 'D': 'Draw'})

# 2. Buat fitur
df['goal_diff'] = df['FTHG'] - df['FTAG']
df['home_attack'] = df['FTHG']
df['away_attack'] = df['FTAG']

# 3. Ranking (sementara pakai angka acak)
df['home_rank'] = np.random.randint(1, 10, len(df))
df['away_rank'] = np.random.randint(1, 10, len(df))

# 4. Siapkan data untuk training
X = df[['goal_diff', 'home_attack', 'away_attack', 'home_rank', 'away_rank']]
y = df['result']
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

# 5. Latih model
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# 6. Uji akurasi
y_pred = model.predict(X_test)
acc = accuracy_score(y_test, y_pred)
print(f"Akurasi model: {acc:.2f}")

# 7. Simpan model
os.makedirs('model', exist_ok=True)
joblib.dump(model, 'model/predictor.pkl')
print("Model berhasil disimpan di model/predictor.pkl\n")

# 8. Prediksi interaktif berdasarkan nama tim
home_team = input("Masukkan nama tim Home: ")
away_team = input("Masukkan nama tim Away: ")

# Ambil data terakhir untuk kedua tim
home_matches = df[df['HomeTeam'] == home_team]
away_matches = df[df['AwayTeam'] == away_team]

if len(home_matches) == 0 or len(away_matches) == 0:
    print("⚠️ Tim tidak ditemukan di data!")
else:
    # Ambil gol terakhir (atau rata-rata)
    home_attack = int(home_matches['FTHG'].iloc[-1])
    away_attack = int(away_matches['FTAG'].iloc[-1])

    goal_diff = home_attack - away_attack
    home_rank = np.random.randint(1, 10)
    away_rank = np.random.randint(1, 10)

    sample_input = np.array([[goal_diff, home_attack, away_attack, home_rank, away_rank]])
    pred = model.predict(sample_input)

    print(f"\nPrediksi Hasil pertandingan {home_team} vs {away_team} : {pred[0]}")
