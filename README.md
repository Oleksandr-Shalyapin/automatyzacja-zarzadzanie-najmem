# Demo: automatyzacja dla zarządzania najmem długoterminowym

Wersja porównawcza do prototypu dla usług lokalnych — ten sam silnik
(natychmiastowa odpowiedź, priorytety, alerty, follow-upy, raport),
inny ból klienta. Przygotowana, żeby wybór branży opierał się na
konkrecie, a nie na opisie.

## Co robi system

1. **Natychmiastowa odpowiedź** na zapytanie o ogłoszenie, z pytaniami
   kwalifikującymi wyłącznie o kryteria obiektywne: termin wprowadzenia,
   liczba osób, zwierzęta, budżet.
2. **Priorytet leada** — wysoki, gdy termin jest bliski, budżet pasuje
   do czynszu, a kandydat proponuje konkretny termin oględzin.
3. **Alert do koordynatora** przy pilnych zgłoszeniach usterek
   (np. zalanie, brak ogrzewania zimą) — te nie czekają w kolejce.
4. **Follow-upy** po 24 h i 3 dniach do kandydatów bez odpowiedzi,
   z propozycją terminów oględzin.
5. **Raport tygodniowy** — zapytania, umówione oględziny, usterki,
   mieszkania bez najemcy, szacowana wartość portfela pod obsługą.

Żadna wiadomość nie wychodzi bez akceptacji człowieka w okresie pilota.
Dane kandydatów: minimalizacja, bez kopii dokumentów tożsamości
w systemie automatyzacji (RODO).

## Ekonomia celu

5 firm zarządzania najmem × 2 000 zł/mies. = 10 000 zł/mies.
Klient docelowy: firma z portfelem 80+ mieszkań, dla której abonament
jest tańszy niż kolejna osoba do obsługi wiadomości.

## Pliki

- `zapytania_przykladowe.csv` — 8 przykładowych zapytań i zgłoszeń
- `automatyzacja_wynajem.py` — prototyp klasyfikacji i priorytetów
- `raport.md` — raport wygenerowany przez prototyp

## Timing startu (grudzień 2026)

Okres 21 grudnia – 6 stycznia to martwy sezon na zimne kontakty
z właścicielami firm (święta, Nowy Rok, Trzech Króli). Rozsądny układ:

- **Do 6 stycznia:** wybór branży, lista 20 firm, dopracowanie demo.
- **Od 7 stycznia (czwartek):** pierwsze rozmowy problemowe.
- Kryterium walidacji bez zmian: min. 1 płatny pilot w 14 dni
  od startu rozmów, zanim wydasz budżet startowy.
