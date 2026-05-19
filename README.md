# TagsBikez Backend — Django REST API

## Quick Start (Local Development)

```bash
# 1. Activate virtual environment
venv\Scripts\activate          # Windows
source venv/bin/activate       # Mac/Linux

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run migrations (uses SQLite by default — no setup needed)
python manage.py migrate

# 4. Create admin user
python manage.py createsuperuser

# 5. Start server
python manage.py runserver
```

Server runs at: http://127.0.0.1:8000/
Admin panel:    http://127.0.0.1:8000/admin/

---

## API Endpoints

| Method | URL | Description |
|--------|-----|-------------|
| GET | /api/categories/ | List all active categories |
| GET | /api/categories/{slug}/ | Category detail + about + bottom sections |
| GET | /api/motorcycles/ | List all active motorcycles |
| GET | /api/motorcycles/{slug}/ | Motorcycle detail + features |
| GET | /api/category-about/ | Category about sections |
| GET | /api/bottom-sections/ | Category bottom sections |
| GET | /api/about/ | About page |
| GET | /api/about/{id}/ | About detail + leadership + gallery |
| GET | /api/leadership/ | Leadership members |
| GET | /api/gallery/ | Gallery images |

### Query Filters

```
/api/motorcycles/?category=classic        # filter by category slug
/api/motorcycles/?is_active=true
/api/categories/?name=hunter              # partial name search
/api/leadership/?about_page=1
/api/gallery/?is_active=true
```

### Pagination

All list endpoints return:
```json
{
  "count": 42,
  "next": "http://localhost:8000/api/motorcycles/?page=2",
  "previous": null,
  "results": [...]
}
```

Use `?page_size=N` (max 100) to change page size.

---

## PostgreSQL (Production)

Set these environment variables:

```
DB_ENGINE=django.db.backends.postgresql
DB_NAME=tagsbikez_db
DB_USER=tagsbikez_user
DB_PASSWORD=yourpassword
DB_HOST=localhost
DB_PORT=5432
```

---

## Project Structure

```
tagsbikez_backend/
├── manage.py               ← run from here
├── requirements.txt
├── .env.example
├── config/
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
├── apps/
│   ├── api/                ← views, serializers, filters, urls
│   ├── categories/         ← ProductCategory models
│   ├── motorcycles/        ← MotorcycleProduct models
│   └── about/              ← AboutPage models
├── media/                  ← uploaded files (auto-created)
└── static/
```
