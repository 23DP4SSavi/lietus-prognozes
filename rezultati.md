# Rezultātu interpretācija

## Dati un tīrīšana

`weatherAUS.csv` satur Austrālijas meteoroloģisko staciju dienas novērojumus. Sākotnējā failā bija 145 460 datu rindas un 23 kolonnas. `RainTomorrow` norāda, vai nākamajā dienā stacijā reģistrēts lietus. Novērojumus apkopoja Austrālijas Meteoroloģijas birojs. Šī CSV versija ir pieejama [Kaggle datu kopā Rain in Australia](https://www.kaggle.com/datasets/jsphyg/weather-dataset-rattle-package).

Atlasīju sešus tās pašas dienas mērījumus un mērķa kolonnu `RainTomorrow`. Datumu paturēju sadalījumam laikā, bet stacijas nosaukumu izmantoju, lai varētu atrast konkrētu kļūdaino novērojumu.

- Izmetu **3 267** rindas bez `RainTomorrow`, jo tajās nebija zināms, vai nākamajā dienā lija.
- No atlikušajām rindām izmetu **22 173**, kurās trūka vismaz viena no sešiem izvēlētajiem mērījumiem.
- Kopā izmetu **25 440** rindas. Failā `tirs.csv` palika **120 020** rindas.

## Modelis un bāzes līnija

Lēmumu koks ar maksimālo dziļumu 5 prognozē, vai Austrālijas stacijā nākamajā dienā līs. Apmācībai izmantoju 92 863 novērojumus ar datumu līdz 2015. gada 8. augustam. Pārbaudei izmantoju atlikušos 27 157 novērojumus, sākot ar 2015. gada 9. augustu.

| Metode | Pareizo atbilžu īpatsvars testā |
| --- | ---: |
| Lēmumu koks | 84,08% |
| Bāzes līnija, kas vienmēr prognozē treniņā biežāko atbildi `No` | 78,47% |

Modelis uzlabo rezultātu par **5,62 procentpunktiem**, rēķinot no nenoapaļotām vērtībām. Šajā testā starpība ir vērā ņemama, jo modelis pareizi prognozēja vēl 1 525 gadījumus. Tomēr tas palaida garām 3 544 no 5 848 lietus gadījumiem jeb aptuveni 61%.

## Divi svarīgākie mērījumi

1. **`Humidity3pm` (0,7756).** Pēcpusdienas relatīvais mitrums var liecināt par mitru gaisa masu, kas saglabājas arī nākamajā dienā.
2. **`WindGustSpeed` (0,1098).** Spēcīgākas vēja brāzmas var pavadīt atmosfēras frontes, kas maina laikapstākļus un var atnest nokrišņus.

Šīs vērtības rāda katra mērījuma daļu no kopējā klašu sajaukuma samazinājuma koka dalījumos. Tās raksturo apmācīto koku.

## Konkrēta testa kļūda

| Datums | Stacija | MinTemp | MaxTemp | Rainfall | WindGustSpeed | Humidity3pm | Pressure3pm | Faktiski | Prognoze |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 2015-08-10 | Albury | 3,8 °C | 15,1 °C | 0 mm | 31 km/h | 58% | 1 011,6 hPa | `Yes` | `No` |

Koks šo novērojumu novirzīja uz zaru, kurā pēcpusdienas mitrums bija zem 71,5%, vēja brāzmas nepārsniedza 47 km/h un tajā dienā praktiski nebija nokrišņu. Koka gala grupā 78% treniņa novērojumu nākamajā dienā bija bez lietus, tādēļ koks prognozēja `No`. Iespējams, vēlāk stacijai pietuvojās nokrišņu zona, kuru no šīs dienas vietējiem mērījumiem nevarēja paredzēt.

## Lietojuma ierobežojums

Šo modeli nedrīkst izmantot, lai vienu pašu izlemtu, vai pašvaldībai jāizsūta plūdu brīdinājums. Tas prognozē tikai lietus esamību un nevar novērtēt nokrišņu daudzumu, intensitāti vai ūdens līmeni.

## Pašvērtējums

Izdevās iztīrīt datus un jaunākajos novērojumos pārspēt bāzes līniju. Neizdevās pareizi prognozēt lielāko daļu lietus gadījumu. Nākamreiz treniņa datos atsevišķi pārbaudītu, vai lielāks svars lietus klasei uzlabo lietus gadījumu atpazīšanu.
