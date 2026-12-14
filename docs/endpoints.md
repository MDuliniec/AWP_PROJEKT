# Lista endpointów API (prefiks `/api`)

| Grupa | Metoda i ścieżka | Opis | Etap |
|---|---|---|---|
| System | `GET /health` | Status aplikacji | 1 ✅ |
| Auth | `POST /auth/register` | Rejestracja | 2 |
| Auth | `POST /auth/login` | Logowanie, token JWT | 2 |
| Auth | `GET /auth/me` | Profil zalogowanego użytkownika | 2 |
| Lokalizacje | `GET /locations/search?q=` | Wyszukiwanie miejscowości | 2 |
| Lokalizacje | `GET /locations/{id}` | Szczegóły lokalizacji | 2 |
| Ulubione | `GET /favorites?q=` | Lista ulubionych (z filtrem) | 3 |
| Ulubione | `POST /favorites` | Dodanie do ulubionych | 3 |
| Ulubione | `DELETE /favorites/{id}` | Usunięcie z ulubionych | 3 |
| Pogoda | `GET /weather/current?location_id=` | Aktualna pogoda | 2 |
| Pogoda | `GET /weather/forecast?location_id=&days=` | Prognoza | 2 |
| Pogoda | `GET /weather/compare?location_ids=1,2,3` | Porównanie lokalizacji | 3 |
| Pogoda | `GET /weather/history?location_id=&date_from=&date_to=` | Zapisana historia | 3 |
| Aktywności | `GET /activities` | Słownik aktywności | 2 |
| Preferencje | `GET/POST /preferences`, `PUT/DELETE /preferences/{id}` | CRUD preferowanych warunków | 3 |
| Raporty | `GET/POST /reports`, `GET/DELETE /reports/{id}` (`?format=csv`) | Zestawienia pogodowe | 5 |
| Analityka (DS) | `GET /recommendations?location_id=&date=` | Ranking aktywności (ocena 0–100) | 5 |
| Analityka (DS) | `GET /analytics/forecast?location_id=&parameter=&days=` | Prognoza parametru (regresja) | 5 |
| Dashboard | `GET /dashboard/summary` | Dane zbiorcze do wykresów | 5 |

Kody statusu: 200/201/204, 400/422 (walidacja), 401/403, 404, 502 (awaria zewnętrznego API).
