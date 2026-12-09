
# BookFlow - Diagram C4 poziom 2 - Lab 3

## Aktualizacja architektury systemu

Diagram uwzglednia proponowane decyzje architektoniczne ADR-001, ADR-002 oraz ADR-003.

```mermaid
flowchart TB
    C[Czytelnik]
    B[Bibliotekarz]
    K[Kierownik biblioteki]

    subgraph BookFlow["System BookFlow"]
        WEB["Aplikacja internetowa"]

        subgraph API["Backend - modularny monolit"]
            AUTH["Modul uzytkownikow"]
            CAT["Modul katalogu"]
            RES["Modul rezerwacji"]
            LOAN["Modul wypozyczen"]
            NOT["Modul powiadomien"]
        end

        DB[("PostgreSQL - baza danych i Transactional Outbox")]
        WORKER["Proces roboczy powiadomien"]
    end

    EMAIL["Zewnetrzna usluga e-mail"]

    C -->|HTTPS| WEB
    B -->|HTTPS| WEB
    K -->|HTTPS| WEB

    WEB -->|REST API / HTTPS| API

    AUTH -->|SQL| DB
    CAT -->|SQL| DB
    RES -->|SQL| DB
    LOAN -->|SQL| DB
    NOT -->|Zapis zadan wysylki| DB

    DB -->|Pobieranie zadan| WORKER
    WORKER -->|Aktualizacja statusu| DB
    WORKER -->|Wysylka wiadomosci| EMAIL
    EMAIL -->|Powiadomienie| C
```

## Elementy architektury

- Aplikacja internetowa - interfejs uzytkownika.
- Backend - modularny monolit odpowiedzialny za logike biznesowa.
- PostgreSQL - relacyjna baza danych.
- Transactional Outbox - przechowywanie zadan wysylki powiadomien.
- Proces roboczy - asynchroniczna obsluga powiadomien.
- Zewnetrzna usluga e-mail - dostarczanie wiadomosci.

## Powiazanie z decyzjami architektonicznymi

- [ADR-001 - Wybor stylu architektury](decyzje/ADR-001.md)
- [ADR-002 - Wybor bazy danych](decyzje/ADR-002.md)
- [ADR-003 - Obsluga powiadomien](decyzje/ADR-003.md)

## Najwazniejsze zmiany wzgledem Lab 2

- Wprowadzenie modularnego monolitu.
- Okreslenie odpowiedzialnosci modulow.
- Wybor PostgreSQL jako bazy danych.
- Zastosowanie wzorca Transactional Outbox.
- Oddzielenie wysylki powiadomien od procesu rezerwacji.
- Uwzglednienie odpornosci na awarie uslugi e-mail.
