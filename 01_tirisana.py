import pandas as pd
from pathlib import Path

mape = Path(__file__).resolve().parent

# Nolasa oriģinālos datus, nemainot avota failu.
dati = pd.read_csv(mape / "dati" / "weatherAUS.csv")
print("Rindas sākumā:", len(dati))

# Atlasa sešus šīs dienas mērījumus un mērķi, paturot datumu sadalījumam laikā un vietu kļūdu analīzei.
kolonnas = [
    "Date", "Location", "MinTemp", "MaxTemp", "Rainfall",
    "WindGustSpeed", "Humidity3pm",
    "Pressure3pm", "RainTomorrow"
]
dati = dati[kolonnas].copy()

# Izmet rindas bez RainTomorrow, jo tām nav zināma pareizā atbilde par nākamās dienas lietu.
pirms = len(dati)
dati = dati.dropna(subset=["RainTomorrow"])
print("Izmestās rindas bez RainTomorrow:", pirms - len(dati))

# Izmet rindas ar NA kādā no sešiem mērījumiem, lai kokam nodotu pilnus novērojumus.
pirms = len(dati)
dati = dati.dropna(subset=kolonnas[2:-1])
print("Izmestās rindas ar trūkstošiem rādītājiem:", pirms - len(dati))

# Ieraksta atlasītos pilnos novērojumus tirs.csv, ko pēc tam nolasa modeļa skripts.
dati.to_csv(mape / "tirs.csv", index=False)
print("Rindas beigās:", len(dati))
