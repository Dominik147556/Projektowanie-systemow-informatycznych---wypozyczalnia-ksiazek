# BookFlow - Wypozyczalnia ksiazek

Projekt semestralny - Projektowanie systemow informatycznych.

## Sklad grupy

- Adam Kilisz - 178996
- Dominik Chachula - 147556
- Lukasz Nowak - 170785
- Dawid Oblonczek - 171366

## Cel projektu

Zaprojektowanie internetowego systemu obslugi wypozyczen ksiazek, umozliwiajacego czytelnikom rezerwowanie egzemplarzy, sprawdzanie ich dostepnosci oraz kontrolowanie terminow zwrotu.

## Zakres systemu

- Katalog ksiazek.
- Rezerwacje egzemplarzy.
- Wypozyczenia i zwroty.
- Przedluzanie wypozyczen.
- Kolejka oczekujacych.
- Powiadomienia e-mail.
- Obsluga zagubionych egzemplarzy.

Platnosci online, e-booki oraz rekomendacje AI pozostaja poza zakresem projektu.

## Laboratorium 1 - Analiza wymagan

- [Dokumentacja wymagan](docs/wymagania.md)
- [Dokumentacja wykorzystania AI](docs/ai-log.md)

Tag: `v0.1-wymagania`

## Laboratorium 2 - Modelowanie systemu

- [Architektura systemu](docs/architektura.md)
- [Event storming](docs/zdarzenia.md)
- [Log poprawek](docs/log-poprawek.md)

Tag: `v0.2-model`

## Diagramy

- Diagram C4 - poziom 1 (kontekst).
- Diagram C4 - poziom 2 (kontenery).
- Diagram sekwencji - udana rezerwacja.
- Diagram sekwencji - blad rezerwacji.
- Maszyna stanow - rezerwacja ksiazki.

Diagramy dostepne sa w formacie PNG oraz Mermaid.

## Wewnetrzna analiza techniczna

- #1 - Obsluga jednoczesnej rezerwacji ksiazki.
- #2 - Automatyczne wygasanie nieodebranych rezerwacji.
- #3 - Obsluga bledow wysylania powiadomien e-mail.

## Status projektu

- Przygotowano dokumentacje Laboratorium 1.
- Przygotowano dokumentacje Laboratorium 2.
- Uporzadkowano strukture repozytorium.
- Utworzono diagramy oraz oznaczenia wersji.
- Przeprowadzono wewnetrzna analize techniczna.

Recenzja krzyzowa nie zostala przeprowadzona.
Samodzielny event storming pozostaje do potwierdzenia.

Oba tagi utworzono po przeslaniu dokumentacji obu laboratoriow do repozytorium.
