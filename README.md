1. Prosty system obliczeniowy

> - Funkcja `fizzbuzz(number)` zwraca:
> - `"Fizz"`, gdy liczba jest podzielna przez 3,
> - `"Buzz"`, gdy liczba jest podzielna przez 5,
> - `"FizzBuzz"`, gdy liczba jest podzielna przez 3 i przez 5,
> - w pozostałych przypadkach – liczbę jako tekst (np. `"7"`).

2. Prosty system zgłoszeń błędów

> Klasa `BugTracker`:
> 1. Nowy tracker nie ma otwartych zgłoszeń.
> 2. `report(title, severity="medium")` dodaje zgłoszenie i zwraca jego numer (kolejne: 1, 2, 3…).
> 3. Dopuszczalne priorytety (severity): `low`, `medium`, `high`, `critical`; inny → `ValueError`.
> 4. Tytuł nie może być pusty ani składać się z samych spacji → `ValueError`.
> 5. `get(bug_id)` zwraca zgłoszenie; nieistniejący numer → `KeyError`.
> 6. `close(bug_id)` zamyka zgłoszenie – nie jest już na liście otwartych.
> 7. `count_by_severity(severity)` – liczba **otwartych** zgłoszeń o danym priorytecie.

 3. Ćwiczenie podsumowujące – walidator hasła

**Wymagania** – funkcja `validate_password(password)` zwraca **listę błędów** (pusta lista = hasło poprawne):

| Reguła | Komunikat błędu |
|---|---|
| co najmniej 8 znaków | `"too short"` |
| co najmniej jedna cyfra | `"no digit"` |
| co najmniej jedna wielka litera | `"no uppercase letter"` |
| co najmniej jeden znak specjalny (`string.punctuation`) | `"no special character"` |

Dodatkowo `is_valid_password(password)` zwraca `True`/`False`.
