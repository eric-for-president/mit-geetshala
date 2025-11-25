# Geetshala Django Project - AI Coding Instructions

## Project Overview
This is a Django 5.2 music catalog web application with a single `songs` app that displays song listings and details. The project uses SQLite3 for persistence, though models are not yet implemented (data is currently hardcoded in views).

**Key Directory Structure:**
- `geetshala/` - Project configuration (settings, urls, wsgi)
- `songs/` - Main app with views, urls, and templates
- `templates/` - Global templates (404.html)
- `myenv/` - Python 3.12 virtual environment

## Architecture & Data Flow

### Request Routing
1. **Main URL Config** (`geetshala/urls.py`): Routes to admin and includes songs app URLs
2. **Songs URLs** (`songs/urls.py`): Three routes:
   - `''` → `index()` - Root endpoint
   - `'songs/'` → `song_list()` - All songs display
   - `'songs/<int:song_id>/'` → `song_detail()` - Individual song detail

### Views Design
- **Views are controllers** (noted in `songs/views.py` comment)
- Currently using **hardcoded sample data** in `SONGS` list - no database queries yet
- Views render HTML templates with context dictionaries
- Pattern: `render(request, "template_name.html", {"key": value})`
- Error handling: Return 404 HttpResponse if song not found

### Templates
- **Global**: `templates/404.html` (custom 404 with gradient styling)
- **App-specific**: `songs/templates/song_list.html`, `songs/templates/song_detail.html`
- Template variables passed via view context (e.g., `{{song_id}}`, `{{name}}`)

### Database Configuration
- **Current**: SQLite3 (db.sqlite3)
- **Multi-environment setup** in settings.py (default, staging, production - all using SQLite)
- **Models** (`songs/models.py`): Currently empty - no ORM models defined yet
- **Migration pattern**: Assumes standard Django migration workflow when models are added

## Critical Settings & Configuration
- `DEBUG = True` (development only - change for production)
- `ALLOWED_HOSTS = ["*"]` (permissive - restrict in production)
- `SECRET_KEY` exposed in settings (move to env variables in production)
- `TEMPLATES['DIRS']` points to root `templates/` folder
- `APP_DIRS = True` allows app-specific template directories

## Developer Workflows

### Running the Project
```bash
# Activate virtual environment
source myenv/bin/activate

# Run development server
python manage.py runserver

# Access application
# - Home: http://localhost:8000/songs/
# - Song List: http://localhost:8000/songs/songs/
# - Song Detail: http://localhost:8000/songs/songs/1/ (song_id=1)
# - Admin: http://localhost:8000/admin/
```

### Database Operations
```bash
# Create/apply migrations
python manage.py makemigrations
python manage.py migrate

# Access Django shell
python manage.py shell
```

## Project-Specific Patterns & Conventions

### View Implementation Pattern
- Use `get_object_or_404()` for safe model lookups (currently unused - using list iteration)
- Render pattern: Always include request context processor in templates
- Sample views currently use list comprehension for mock data lookup (line in `song_detail()`)

### Common Issues & Quirks
1. **Context passing bug**: `song_detail()` passes `"song":"song"` (string literal, not variable)
2. **Data evolution**: Code is structured for eventual migration to database models - keep SONGS list as transition pattern
3. **URL naming**: Songs app mounts at `songs/` with internal route `songs/` → double nesting (`/songs/songs/`)

### File Organization
- No apps registered in `songs/admin.py` yet (add when models are created)
- Custom 404 handler defined in `geetshala/views.py` and routed in `geetshala/urls.py`
- Templates split between global and app-level directories

## Integration Points & Dependencies

### External Dependencies
- Django 5.2.8 (in `myenv/lib/python3.12/site-packages/`)
- asgiref 3.11.0 (async framework support)
- sqlparse 0.5.3 (SQL query formatting)

### Command Line Tools
- `manage.py` - Standard Django CLI (runserver, makemigrations, migrate, createsuperuser, etc.)
- `django-admin` - Available in virtualenv `bin/`

## Next Steps for Extension
- Implement `Song` model in `songs/models.py` to replace SONGS hardcoded list
- Register `Song` in `songs/admin.py` for admin interface
- Update views to use QuerySet instead of list iteration
- Migrate database to use actual Song model instances
- Consider adding form validation and slug fields for cleaner URLs

