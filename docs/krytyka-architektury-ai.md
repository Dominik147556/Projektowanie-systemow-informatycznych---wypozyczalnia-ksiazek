
# BookFlow - Krytyka architektury przez AI - Lab 3

## Cel analizy

Identyfikacja potencjalnych problemow architektury systemu BookFlow oraz ocena proponowanych decyzji architektonicznych.

## Polecenie przekazane AI

Przeanalizuj proponowana architekture systemu BookFlow, wykorzystujaca modularny monolit, baze danych PostgreSQL oraz asynchroniczna obsluge powiadomien z wykorzystaniem wzorca Transactional Outbox.

Wskaz potencjalne zagrozenia, slabe strony oraz sposoby ograniczenia ryzyka.

## Wyniki analizy AI

| Nr | Problem | Ryzyko | Proponowane rozwiazanie |
|---|---|---|---|
| 1 | Awaria glownej aplikacji | Wysokie | Monitorowanie aplikacji i automatyczny restart |
| 2 | Awaria bazy danych | Wysokie | Regularne kopie zapasowe i testowanie odtwarzania danych |
| 3 | Jednoczesna rezerwacja egzemplarza | Wysokie | Transakcje i ograniczenia bazodanowe |
| 4 | Awaria uslugi e-mail | Srednie | Transactional Outbox i ponawianie wysylki |
| 5 | Rosnaca liczba niewyslanych powiadomien | Srednie | Monitorowanie kolejki i limit ponowien |
| 6 | Nadmierne zaleznosci pomiedzy modulami | Srednie | Jasno okreslone interfejsy modulow |
| 7 | Nieautoryzowany dostep do danych | Wysokie | Kontrola uprawnien, HTTPS i bezpieczne przechowywanie hasel |
| 8 | Spadek wydajnosci katalogu | Srednie | Indeksy bazodanowe i testy wydajnosciowe |
| 9 | Wielokrotna wysylka tego samego powiadomienia | Srednie | Identyfikatory wiadomosci i mechanizm deduplikacji |

## Ocena decyzji architektonicznych

### ADR-001 - Modularny monolit

- Odpowiedni dla niewielkiego zespolu projektowego.
- Ogranicza zlozonosc infrastruktury.
- Wymaga zachowania granic pomiedzy modulami.
- Utrudnia niezalezne skalowanie poszczegolnych funkcjonalnosci.

### ADR-002 - PostgreSQL

- Zapewnia obsluge transakcji.
- Ulatwia zachowanie spojnosci danych.
- Pozwala stosowac ograniczenia integralnosci.
- Wymaga regularnego wykonywania kopii zapasowych.

### ADR-003 - Transactional Outbox

- Oddziela proces rezerwacji od wysylania powiadomien.
- Pozwala zachowac zadania wysylki podczas awarii poczty.
- Wymaga monitorowania procesu roboczego.
- Nie gwarantuje samodzielnie jednokrotnego dostarczenia wiadomosci.

## Proponowane usprawnienia

- Dodanie mechanizmu monitorowania aplikacji.
- Wprowadzenie regularnych kopii zapasowych.
- Rejestrowanie bledow systemowych.
- Testowanie jednoczesnych rezerwacji.
- Ograniczenie liczby prob wysylania powiadomien.
- Kontrola uprawnien uzytkownikow.
- Monitorowanie niewyslanych powiadomien.
- Ograniczenie ryzyka powielania wiadomosci.

## Wnioski

Proponowana architektura jest odpowiednia dla zakresu projektu BookFlow. Modularny monolit ogranicza zlozonosc systemu, PostgreSQL wspiera spojnosc danych, a Transactional Outbox zwieksza odpornosc procesu rezerwacji na awarie uslugi pocztowej.

Zastosowanie mikroserwisow na obecnym etapie nie jest konieczne i mogloby niepotrzebnie zwiekszyc zlozonosc projektu.

## Status analizy

Analiza zostala przygotowana przy wykorzystaniu ChatGPT na podstawie proponowanej architektury systemu.

Wskazane zagrozenia i usprawnienia wymagaja weryfikacji przez zespol projektowy. Nie stanowia wynikow testow dzialajacej aplikacji.
