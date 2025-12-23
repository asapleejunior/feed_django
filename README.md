# Django Feed - Test Project

A simple Django test project implementing a social feed application with messaging and commenting features.

## 📋 Description

This is a test project built with Django to explore and demonstrate basic Django functionality including:
- User authentication
- Message posting
- Commenting system
- Admin interface
- Static files management

## 🚀 Features

- **Post Messages**: Users can create and share messages
- **Comment System**: Reply to messages with comments
- **User Profiles**: Automatic avatar generation with user initials
- **Responsive Design**: Modern UI with blue-teal gradient theme
- **Admin Panel**: Django admin interface for content management

## 🛠️ Technologies

- **Backend**: Django 6.0
- **Database**: SQLite3
- **Frontend**: HTML, CSS (Poppins font)
- **Language**: Python 3.x

## 📦 Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd "Django Valencio"
   ```

2. **Create and activate virtual environment**
   ```bash
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1  # Windows
   source .venv/bin/activate      # Linux/Mac
   ```

3. **Install dependencies**
   ```bash
   pip install django
   ```

4. **Run migrations**
   ```bash
   python manage.py migrate
   ```

5. **Create superuser (optional)**
   ```bash
   python manage.py createsuperuser
   ```

6. **Start development server**
   ```bash
   python manage.py runserver
   ```

7. **Access the application**
   - Main app: http://127.0.0.1:8000/
   - Admin panel: http://127.0.0.1:8000/admin/

## 📁 Project Structure

```
Django Valencio/
├── essai/                  # Project settings
│   ├── settings.py        # Configuration
│   ├── urls.py            # URL routing
│   └── wsgi.py            # WSGI config
├── feed/                   # Main application
│   ├── models.py          # Database models
│   ├── views.py           # View logic
│   ├── urls.py            # App URLs
│   ├── admin.py           # Admin configuration
│   ├── static/            # Static files (CSS)
│   └── templates/         # HTML templates
├── db.sqlite3             # SQLite database
└── manage.py              # Django management script
```

## 🎨 Design

The application features a modern, clean design with:
- Blue-teal gradient header
- Card-based message layout
- Horizontal layout with avatars
- Smooth animations and hover effects
- Mobile-responsive interface

## 📝 Models

### Message
- `content`: CharField (max 200 characters)
- `created_at`: DateTimeField (auto-generated)
- `user`: ForeignKey to User
- `response_to`: Self-referencing ForeignKey for comments

## ⚙️ Configuration

- **Debug Mode**: Enabled (for development only)
- **Language**: French (fr-fr)
- **Timezone**: Europe/Paris
- **Static URL**: `/static/`

## 🔧 Development

This is a **test project** created for learning and experimentation purposes. It demonstrates:
- Django project structure
- Model-View-Template (MVT) pattern
- Static files handling
- Form processing
- Database relationships

## ⚠️ Note

This is a development/test project and should **not** be used in production without proper security configurations:
- Change `SECRET_KEY`
- Set `DEBUG = False`
- Configure `ALLOWED_HOSTS`
- Use production database
- Set up proper static files serving

## 👤 Author

Valencio - Django Test Project

## 📄 License

This is a test project for educational purposes.

---

**Status**: Test Project ✅  
**Framework**: Django 6.0  
**Purpose**: Learning & Experimentation
