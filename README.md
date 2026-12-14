# WeatherWise

Aplikacja do analizy pogody i planowania aktywności.

## Cel i użytkownicy
Aplikacja pozwala wyszukiwać miejscowości, przeglądać aktualną pogodę i prognozę, zapisywać ulubione lokalizacje,
porównywać warunki oraz otrzymywać rekomendacje aktywności dopasowane do pogody.

## Funkcjonalności
**Podstawowe:** rejestracja i logowanie, wyszukiwanie miejscowości, pogoda bieżąca i prognoza, parametry
(temperatura, opady, wiatr, zachmurzenie), ulubione lokalizacje, porównanie lokalizacji.

**Rozszerzone:** historia pobranych danych, wykresy (Chart.js), preferowane warunki dla aktywności,
rekomendacje aktywności, raporty i zestawienia (CSV), dashboard.

**Elementy Data Science:**
1. Rekomendacja aktywności zależna od pogody (klasyfikacja/scoring dopasowania warunków do aktywności).
2. Prognozowanie wybranego parametru pogodowego na podstawie danych historycznych (scikit-learn).

## TechStack
FastAPI · SQLAlchemy 2.0 · SQLite · Pydantic · JWT · Bootstrap 5 · JavaScript · Chart.js ·
pandas / NumPy / scikit-learn · zewnętrzne API: [Open-Meteo](https://open-meteo.com/).

## Uruchomienie
```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env             # Windows: copy .env.example .env
uvicorn app.main:app --reload
```
- Aplikacja: http://127.0.0.1:8000
- Swagger UI: http://127.0.0.1:8000/docs
- Testy: `pytest`

## Struktura
```
app/
  main.py        # punkt wejścia FastAPI
  core/          # konfiguracja, bezpieczeństwo
  db/            # sesja, baza, dane startowe
  models/        # modele SQLAlchemy
  schemas/       # modele Pydantic
  routers/       # endpointy API
  services/      # Open-Meteo, rekomendacje, prognozowanie
  static/        # CSS, JS
  templates/     # szablony HTML (Bootstrap)
docs/            # endpoints.md, erd.md
tests/
```

## Dokumentacja
- [Lista endpointów](docs/endpoints.md)
- [Schemat bazy danych](docs/erd.md)

## Git
Gałęzie: `main` (stabilna), `develop`, `feature/<nazwa>`. Zmiany przez Pull Requesty.

## Zespół i podział prac

| Osoba | Rola | GitHub |
|---|---|---|
| Jakub Górski | Dane pogodowe i Data Science | [@j4kubgorski](https://github.com/j4kubgorski) |
| Mikołaj Duliniec | Użytkownik, aplikacja i interfejs | [@MDuliniec](https://github.com/MDuliniec) |
| Karol Gryniewicz | Schematy danych, raporty i testy | [@LumineKuroko](https://github.com/LumineKuroko) |

### Jakub: dane pogodowe i Data Science
- integracja z Open-Meteo (`app/services/open_meteo.py`)
- endpointy pogody: bieżąca, prognoza, porównanie, historia
- zapis `weather_snapshots`
- oba elementy Data Science: `recommender.py` i `forecaster.py` oraz ich endpointy
- raporty i eksport CSV

### Mikołaj: użytkownik, aplikacja i interfejs
- autoryzacja, ulubione lokalizacje, preferencje aktywności (CRUD)
- cały frontend: szablony Bootstrap, formularze, tabele, Chart.js, dashboard
- obsługa błędów i komunikatów w interfejsie
- prezentacja wyników Data Science w interfejsie (wykresy, interpretacja)

### Karol: schematy danych, raporty i testy
- weryfikacja schematu `users`, `favorites`, `preferences`
- schematy Pydantic i endpointy
- zapis historii oraz obsługa awarii zewnętrznego API (kod 502)
- testy endpointów pogody
- raporty i eksport CSV
- testy automatyczne (pytest)

### Podział według etapów

| Etap | Jakub | Mikołaj | Karol |
|---|---|---|---|
| 1. Analiza i projekt | Weryfikacja endpointów pogodowych i schematu `weather_snapshots`, wybór parametrów dla DS | Szkic widoków, README | Weryfikacja schematu `users`, `favorites`, `preferences` |
| 2. Backend i baza | `open_meteo.py`, `/locations/search`, `/weather/current`, `/weather/forecast` | Pozostałe modele, `/auth/*`, hasła i JWT, `get_current_user` | Schematy Pydantic, endpointy |
| 3. Podstawowe funkcje | `/weather/compare`, `/weather/history` | CRUD ulubionych i preferencji, walidacja, kody HTTP | Zapis historii, obsługa awarii API (502) |
| 4. Frontend i integracja | Dopasowanie API do potrzeb UI | Logowanie, wyszukiwarka i widok pogody, ulubione, porównanie, formularze preferencji | Testy endpointów pogody |
| 5. Rozszerzenia i DS | `/recommendations`, `/analytics/forecast` | Dashboard, wykresy Chart.js, widoki rekomendacji i prognozy z interpretacją | Raporty i CSV |
| 6. Szlify i prezentacja | Dokumentacja API (Swagger), atrybucja Open-Meteo | Wygląd i ergonomia, komunikaty błędów, README i instrukcja uruchomienia | Testy pytest |

Wspólnie: prezentacja, demonstracja działania i uporządkowanie repozytorium.

### Zasady współpracy
- Gałęzie: `main` (stabilna), `develop`, `feature/<nazwa>`; zmiany przez Pull Requesty przeglądane przez drugą osobę.
- Format odpowiedzi API uzgodniony i opisany w [docs/endpoints.md](docs/endpoints.md).
- Do czasu podpięcia prawdziwych danych endpointy pogodowe mogą zwracać dane testowe (mock), aby frontend nie czekał na backend.