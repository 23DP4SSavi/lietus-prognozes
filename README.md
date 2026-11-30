# Lietus prognoze Austrālijas meteoroloģiskajām stacijām

Projekts izmanto šīs dienas laikapstākļu mērījumus, lai ar lēmumu koku prognozētu, vai nākamajā dienā līs. Modeļa precizitāti salīdzina ar biežākās atbildes prognozi, izmantojot jaunākos novērojumus kā testa kopu.

## Palaišana

No repozitorija mapes ar Python 3.11–3.13 izpildi šīs komandas. Projektam vajadzīgas bibliotēkas **pandas** un **scikit-learn**.

```powershell
python -m pip install -r requirements.txt
python 01_tirisana.py
python 02_modelis.py
```

`01_tirisana.py` nolasa `dati/weatherAUS.csv`, izvada izlaisto rindu skaitu un saglabā `tirs.csv`. `02_modelis.py` apmāca un novērtē modeli, izvada divus svarīgākos mērījumus un parāda konkrētu testa kļūdu.

Datu avots ir norādīts [dati/AVOTS.txt](dati/AVOTS.txt). Eksperimenta rezultāti un modeļa ierobežojumi ir aprakstīti [rezultati.md](rezultati.md).
