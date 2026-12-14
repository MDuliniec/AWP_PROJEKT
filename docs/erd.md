# Schemat bazy danych (wstępny)

```mermaid
erDiagram
    users ||--o{ favorite_locations : ma
    locations ||--o{ favorite_locations : jest
    locations ||--o{ weather_snapshots : posiada
    users ||--o{ activity_preferences : definiuje
    activities ||--o{ activity_preferences : dotyczy
    users ||--o{ reports : tworzy
    locations ||--o{ reports : dotyczy

    users {
        int id PK
        string email UK
        string username
        string password_hash
        datetime created_at
    }

    locations {
        int id PK
        string name
        string country
        string admin1
        float latitude
        float longitude
        int external_id UK
    }

    favorite_locations {
        int id PK
        int user_id FK
        int location_id FK
        datetime added_at
    }

    weather_snapshots {
        int id PK
        int location_id FK
        datetime fetched_at
        date forecast_date
        float temp_min
        float temp_max
        float temp_avg
        float precipitation_mm
        float wind_speed_max
        float cloud_cover_pct
        int weather_code
        string kind
    }

    activities {
        int id PK
        string name UK
        string icon
        string description
    }

    activity_preferences {
        int id PK
        int user_id FK
        int activity_id FK
        float temp_min
        float temp_max
        float max_precip_mm
        float max_wind
        float max_cloud_pct
    }

    reports {
        int id PK
        int user_id FK
        int location_id FK
        date date_from
        date date_to
        datetime created_at
        json summary_json
    }
```