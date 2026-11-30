# Rezultāti

## Dati un tīrīšana

Izmantoju Austrālijas meteoroloģisko staciju mērījumus. Sākumā failā `weatherAUS.csv` bija 145 460 rindas un 23 kolonnas. Kolonnā `RainTomorrow` ir atbilde, kuru mēģināju paredzēt: vai attiecīgajā stacijā nākamajā dienā lija. Datus apkopoja Austrālijas Meteoroloģijas birojs, un CSV fails ir pieejams [Kaggle datu kopā Rain in Australia](https://www.kaggle.com/datasets/jsphyg/weather-dataset-rattle-package).

Prognozei izvēlējos sešus tās pašas dienas mērījumus. Datums palīdzēja sadalīt datus vecākos un jaunākos novērojumos, bet pēc stacijas nosaukuma varēju atrast, kur modelis kļūdījās.

- Izmetu **3 267** rindas bez `RainTomorrow`, jo tajās nebija zināms, vai nākamajā dienā lija.
- No atlikušajām rindām izmetu **22 173**, kurās trūka vismaz viena no sešiem izvēlētajiem mērījumiem.
- Kopā izmetu **25 440** rindas. Failā `tirs.csv` palika **120 020** rindas.

## Cik labi modelis prognozēja?

Izmantoju lēmumu koku, kas pēc dienas mērījumiem prognozē, vai rīt līs. Pirms atbildes koks var uzdot līdz pieciem jautājumiem par mērījumiem, piemēram, vai pēcpusdienas mitrums pārsniedz noteiktu robežu. Modeli apmācīju ar 92 863 novērojumiem līdz 2015. gada 8. augustam un pārbaudīju ar 27 157 jaunākiem novērojumiem, sākot no 9. augusta.

| Metode | Pareizo atbilžu īpatsvars testā |
| --- | ---: |
| Lēmumu koks | 84,08% |
| Bāzes līnija — vienmēr prognozēt «rīt nelīs», jo tā bija biežākā atbilde treniņa datos | 78,47% |

Salīdzinot nenoapaļotus rezultātus, modelis bija par **5,62 procentpunktiem** precīzāks. Tā ir jūtama atšķirība, jo modelis pareizi atbildēja vēl 1 525 gadījumos. Vienlaikus tas palaida garām 3 544 no 5 848 gadījumiem, kuros tiešām lija. Tas ir apmēram 61% no visiem lietus gadījumiem testā.

## Divi svarīgākie mērījumi

1. **Pēcpusdienas gaisa mitrums** (`Humidity3pm`, 0,7756). Tas šķiet loģiski, jo mitrs gaiss var saglabāties līdz nākamajai dienai un veicināt nokrišņus.
2. **Vēja brāzmu ātrums** (`WindGustSpeed`, 0,1098). Spēcīgas brāzmas var būt viena no pazīmēm, ka tuvojas laikapstākļu maiņa un līdz ar to arī lietus.

Jo lielāks šis skaitlis, jo vairāk attiecīgais mērījums palīdzēja kokam atšķirt lietus gadījumus no pārējiem.

## Kur modelis kļūdījās?

| Datums | Stacija | MinTemp | MaxTemp | Rainfall | WindGustSpeed | Humidity3pm | Pressure3pm | Faktiski | Prognoze |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 2015-08-10 | Albury | 3,8 °C | 15,1 °C | 0 mm | 31 km/h | 58% | 1 011,6 hPa | `Yes` | `No` |

Albury stacijā tajā dienā nelija, pēcpusdienas mitrums bija 58%, un vēja brāzmas sasniedza 31 km/h. Koks šo rindu ielika grupā, kurā apmēram 78% treniņa novērojumu nākamajā dienā bija bez lietus. Tāpēc tas prognozēja «nelīs», bet nākamajā dienā tomēr lija. Iespējams, nokrišņu zona stacijai pietuvojās vēlāk, nekā tika veikti mērījumi.

## Kam modelis neder?

Pašvaldība nevar balstīt plūdu brīdinājumu tikai uz šo prognozi. Lai lemtu par brīdinājumu, jāzina arī, cik stipri un cik daudz līs un kā mainīsies ūdens līmenis. Modelis pasaka tikai to, vai gaidāms lietus.

## Pašvērtējums

Man izdevās sakārtot datus un iegūt precīzāku rezultātu nekā ar vienkāršu minējumu «rīt nelīs». Modelis palaida garām vairāk nekā pusi lietus gadījumu. Nākamreiz pamēģinātu apmācībā piešķirt lietus piemēriem lielāku svaru un pārbaudītu, vai modelis tad biežāk pamana lietu.
