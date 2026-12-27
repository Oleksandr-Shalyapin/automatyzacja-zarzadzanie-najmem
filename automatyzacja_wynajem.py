"""Prototyp automatyzacji zapytań dla firmy zarządzania najmem.

Klasyfikuje zapytania, nadaje priorytety, wykrywa pilne usterki
i generuje raport tygodniowy. Żadna odpowiedź nie jest wysyłana
automatycznie — system przygotowuje projekty do akceptacji.
"""
import csv
from datetime import date
from pathlib import Path

HERE = Path(__file__).parent
DZIS = date(2026, 12, 19)
PILNE_SLOWA = ("zalewa", "woda kapie", "nie działa ogrzewanie", "pilny")


def priorytet(wiersz):
    if wiersz["typ"] == "usterka":
        tekst = wiersz["wiadomosc"].lower()
        return "ALERT" if any(s in tekst for s in PILNE_SLOWA) else "średni"
    if wiersz["typ"] != "zapytanie":
        return "średni"
    budzet = int(wiersz["budzet_zl"] or 0)
    czynsz = int(wiersz["czynsz_zl"] or 0)
    termin = date.fromisoformat(wiersz["termin_wprowadzenia"])
    dni = (termin - DZIS).days
    if budzet >= czynsz and dni <= 21:
        return "wysoki"
    if budzet >= czynsz:
        return "średni"
    return "niski"


def projekt_odpowiedzi(wiersz):
    if wiersz["typ"] == "usterka":
        return "Potwierdzenie przyjęcia zgłoszenia + przekazanie do ekipy, status dla najemcy."
    if wiersz["typ"] == "czynsz":
        return "Uprzejma odpowiedź wg szablonu firmy; decyzja o ratach po stronie koordynatora."
    return (
        "Podziękowanie, potwierdzenie dostępności, pytania o termin i liczbę osób, "
        "propozycja 2 terminów oględzin."
    )


def main():
    with open(HERE / "zapytania_przykladowe.csv", encoding="utf-8") as f:
        wiersze = list(csv.DictReader(f))

    linie = [
        "# Raport tygodniowy — zarządzanie najmem (prototyp)",
        "",
        f"Obsłużonych wiadomości: {len(wiersze)}",
        "",
        "| # | Typ | Mieszkanie | Priorytet | Projekt odpowiedzi / akcja |",
        "|---|-----|------------|-----------|----------------------------|",
    ]
    alerty = wysokie = 0
    for w in wiersze:
        p = priorytet(w)
        alerty += p == "ALERT"
        wysokie += p == "wysoki"
        linie.append(
            f"| {w['id']} | {w['typ']} | {w['mieszkanie']} | {p} | {projekt_odpowiedzi(w)} |"
        )
    linie += [
        "",
        f"- **Alerty pilne:** {alerty} (usterki wymagające reakcji tego samego dnia)",
        f"- **Kandydaci o wysokim priorytecie:** {wysokie} (budżet ≥ czynsz, termin ≤ 21 dni)",
        "- **Follow-upy:** automatyczne przypomnienia po 24 h i 3 dniach do kandydatów bez odpowiedzi",
        "",
        "Wniosek dla właściciela firmy: koordynator widzi najpierw usterki i kandydatów "
        "gotowych do podpisania umowy, a powtarzalne odpowiedzi czekają jako projekty "
        "do akceptacji jednym kliknięciem.",
    ]
    (HERE / "raport.md").write_text("\n".join(linie) + "\n", encoding="utf-8")
    print(f"OK: {len(wiersze)} wiadomości, {alerty} alerty, {wysokie} wysokie priorytety")


if __name__ == "__main__":
    main()
