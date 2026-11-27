import pandas as pd
from pathlib import Path

mape = Path(__file__).resolve().parent

# Nolasa oriģinālos datus, nemainot avota failu.
dati = pd.read_csv(mape / "dati" / "weatherAUS.csv")
print("Rindas sākumā:", len(dati))

# Atlasa modelim nepieciešamās kolonnas.
kolonnas = [
    "MinTemp", "MaxTemp", "Rainfall",
    "WindGustSpeed", "Humidity3pm",
    "Pressure3pm", "RainTomorrow"
]
dati = dati[kolonnas].copy()

# Izmet rindas, kurās nav zināms,
# vai nākamajā dienā lija.
pirms = len(dati)
dati = dati.dropna(subset=["RainTomorrow"])
print("Izmestās rindas bez RainTomorrow:", pirms - len(dati))

# Izmet rindas ar nepilnīgiem meteoroloģiskajiem
# rādītājiem, lai modelim būtu pilnīgi dati.
pirms = len(dati)
dati = dati.dropna()
print("Izmestās rindas ar trūkstošiem rādītājiem:", pirms - len(dati))

# Saglabā sakārtotos datus jaunā CSV failā.
dati.to_csv(mape / "tirs.csv", index=False)
print("Rindas beigās:", len(dati))