
# BookFlow - Atrybuty jakosci - Lab 3

## Cel dokumentu

Okreslenie najwazniejszych atrybutow jakosciowych systemu BookFlow oraz sposobow ich weryfikacji.

## Atrybuty jakosciowe

| Atrybut | Wymaganie | Rozwiazanie architektoniczne |
|---|---|---|
| Wydajnosc | Czas odpowiedzi do 2 sekund dla typowych operacji | Indeksy PostgreSQL i optymalizacja zapytan |
| Bezpieczenstwo | Dostep do funkcji zgodnie z rola uzytkownika | Uwierzytelnianie, autoryzacja i HTTPS |
| Niezawodnosc | Brak podwojnej rezerwacji egzemplarza | Transakcje i ograniczenia bazodanowe |
| Dostepnosc | Awaria poczty nie blokuje rezerwacji | Transactional Outbox i proces roboczy |
| Utrzymywalnosc | Mozliwosc modyfikowania poszczegolnych modulow | Modularny monolit |
| Skalowalnosc | Obsluga rosnacej liczby uzytkownikow | Optymalizacja bazy danych i skalowanie aplikacji |

## Scenariusze jakosciowe

### Scenariusz 1 - Jednoczesna rezerwacja

- Zrodlo: dwoch czytelnikow.
- Bodziec: jednoczesna rezerwacja tego samego egzemplarza.
- Reakcja: system akceptuje tylko jedna rezerwacje.
- Kryterium: brak podwojnej aktywnej rezerwacji.
- Powiazanie: NF-06, ADR-002.

### Scenariusz 2 - Awaria uslugi e-mail

- Zrodlo: zewnetrzna usluga pocztowa.
- Bodziec: brak mozliwosci wyslania powiadomienia.
- Reakcja: system zachowuje rezerwacje i ponawia wysylke.
- Kryterium: rezerwacja nie zostaje anulowana.
- Powiazanie: ADR-003.

### Scenariusz 3 - Nieaktywny czytelnik

- Zrodlo: uzytkownik z nieaktywnym kontem.
- Bodziec: proba zarezerwowania ksiazki.
- Reakcja: system odrzuca rezerwacje.
- Kryterium: brak utworzonej rezerwacji.
- Powiazanie: R-03.

### Scenariusz 4 - Wydajnosc katalogu

- Zrodlo: czytelnicy korzystajacy z katalogu.
- Bodziec: 50 jednoczesnych uzytkownikow wyszukuje ksiazki.
- Reakcja: system zwraca wyniki wyszukiwania.
- Kryterium: 95% odpowiedzi w czasie do 2 sekund.

### Scenariusz 5 - Rozbudowa systemu

- Zrodlo: programista.
- Bodziec: koniecznosc zmiany sposobu wysylania powiadomien.
- Reakcja: modyfikacja modulu powiadomien i procesu roboczego.
- Kryterium: brak koniecznosci zmiany logiki rezerwacji.
- Powiazanie: ADR-001, ADR-003.

## Plan weryfikacji

- Testy jednostkowe.
- Testy integracyjne z baza danych.
- Testy jednoczesnych rezerwacji.
- Testy wydajnosciowe.
- Symulacja awarii uslugi e-mail.
- Testy uprawnien uzytkownikow.

## Status

Dokument przedstawia proponowane wymagania jakosciowe.
Wartosci liczbowe stanowia cele projektowe do zatwierdzenia.
Testy zostana przeprowadzone po implementacji systemu.
