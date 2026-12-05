# BookFlow - log poprawek modelu - Lab 2

> Ponizsze wpisy dokumentuja proponowane poprawki podczas przygotowania szkicu AI. Nie sa recenzja rzeczywistego sasiedniego zespolu.

| Nr | Diagram | Co zmieniono wzgledem wstepnego szkicu | Dlaczego |
|---|---|---|---|
| 1 | C4 poziom 1 | Dodano kierownika biblioteki | Wystepuje jako aktor w wymaganiach Lab 1. |
| 2 | C4 poziom 1 | Oznaczono poczte jako system zewnetrzny | Dostarczanie e-maili jest poza granica BookFlow. |
| 3 | C4 poziom 2 | Rozdzielono API, kolejke i pracownika powiadomien | Awaria poczty nie moze cofnac rezerwacji. |
| 4 | Sekwencja rezerwacji | Dodano sprawdzenie aktywnego konta | R-03 wymaga aktywnego czytelnika. |
| 5 | Sekwencja konfliktu | Dodano atomowa kontrole zajecia egzemplarza | NF-06 wymaga najwyzej jednej aktywnej rezerwacji. |
| 6 | Maszyna stanow | Rozdzielono rezerwacje zrealizowana od wypozyczenia | Wydanie egzemplarza zamyka rezerwacje, a rozpoczyna wypozyczenie. |
| 7 | Maszyna stanow | Dodano wygasniecie i anulowanie | Model musi uwzgledniac nieodebrana rezerwacje i jej zakonczenie. |

## Wewnetrzna analiza techniczna projektu

Przygotowano trzy zgloszenia techniczne w repozytorium GitHub.

| Issue | Problem | Proponowane rozwiazanie | Status |
|---|---|---|---|
| #1 | Jednoczesna rezerwacja ksiazki | Transakcja bazodanowa | Otwarte |
| #2 | Nieodebrana rezerwacja | Automatyczne wygasanie rezerwacji | Otwarte |
| #3 | Awaria uslugi e-mail | Ponawianie wysylki powiadomien | Otwarte |

Zgloszenia stanowia wewnetrzna analize projektu. Recenzja krzyzowa z innym zespolem nie zostala przeprowadzona.

## Kontrola szesciu pytan
1. Czy strzalki sa nazwane? Tak - w szkicach.
2. Czy nazwy pochodza z domeny? Tak - rezerwacja, egzemplarz, wydanie, zwrot.
3. Czy granica systemu jest jawna? Tak - w C4.
4. Czy diagramy sa zgodne z kryteriami? R-03 i NF-06 - tak, do zatwierdzenia.
5. Czy pokazano bledy? Tak - konflikt i nieaktywne konto.
6. Czy nowa osoba zrozumie model? Opisy pod diagramami to ulatwiaja; do potwierdzenia podczas recenzji.

## Dodatkowe poprawki projektu

| Nr | Zmiana | Uzasadnienie |
|---|---|---|
| 1 | Dodano diagramy w formacie PNG | Latwiejszy podglad dokumentacji |
| 2 | Utworzono folder docs | Uporzadkowanie struktury repozytorium |
| 3 | Dodano tagi v0.1-wymagania i v0.2-model | Oznaczenie etapow projektu |
| 4 | Uzupelniono proponowane decyzje projektowe | Doprecyzowanie zasad biznesowych |
| 5 | Utworzono trzy wewnetrzne Issues | Identyfikacja potencjalnych problemow technicznych |
