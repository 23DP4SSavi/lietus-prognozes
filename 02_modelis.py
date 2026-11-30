from pathlib import Path

import pandas as pd
from sklearn.metrics import accuracy_score
from sklearn.tree import DecisionTreeClassifier


def main():
    mape = Path(__file__).resolve().parent
    dati = pd.read_csv(mape / "tirs.csv", parse_dates=["Date"])
    pazimes = [
        "MinTemp", "MaxTemp", "Rainfall",
        "WindGustSpeed", "Humidity3pm", "Pressure3pm",
    ]

    # Aptuveni 20% jaunāko datumu atstāj testam, visas viena datuma rindas turot kopā.
    datumi = dati["Date"].sort_values().unique()
    robeza = datumi[int(len(datumi) * 0.8)]
    trenins = dati[dati["Date"] < robeza]
    tests = dati[dati["Date"] >= robeza]
    patiesas_atbildes = tests["RainTomorrow"]

    # Dziļuma ierobežojums neļauj kokam veidot ļoti specifiskus noteikumus.
    modelis = DecisionTreeClassifier(max_depth=5, random_state=42)
    modelis.fit(trenins[pazimes], trenins["RainTomorrow"])
    prognozes = modelis.predict(tests[pazimes])

    biezaka_atbilde = trenins["RainTomorrow"].mode().iat[0]
    baze = patiesas_atbildes.eq(biezaka_atbilde).mean()
    precizitate = accuracy_score(patiesas_atbildes, prognozes)
    starpiba = (precizitate - baze) * 100
    print(f"Treniņā: {len(trenins)} rindas līdz {trenins['Date'].max():%Y-%m-%d}")
    print(f"Testā: {len(tests)} rindas no {tests['Date'].min():%Y-%m-%d}")
    print(f"Modeļa precizitāte: {precizitate:.2%} | Bāzes līnija ({biezaka_atbilde}): {baze:.2%}")
    if starpiba > 0:
        print(f"Modelis pārspēj bāzes līniju par {starpiba:.2f} procentpunktiem.")
    else:
        print(f"Modelis nepārspēj bāzes līniju (starpība: {starpiba:+.2f} procentpunkti).")

    svarigums = pd.Series(modelis.feature_importances_, index=pazimes)
    print("\nDivas svarīgākās pazīmes:")
    for pazime, vertiba in svarigums.nlargest(2).items():
        print(f"{pazime}: {vertiba:.4f}")

    lietus_dienas = patiesas_atbildes.eq("Yes")
    neparedzets_lietus = lietus_dienas & (prognozes == "No")
    print(f"Testā ar lietu: {lietus_dienas.sum()} | Modelis neparedzēja lietu: {neparedzets_lietus.sum()}")

    rezultati = tests.assign(Prognoze=prognozes)
    kludas = rezultati[patiesas_atbildes.ne(prognozes)]
    if not kludas.empty:
        print("\nPirmā kļūdainā testa rinda CSV secībā:")
        print(kludas.head(1).to_string(index=False))


if __name__ == "__main__":
    main()
