# Farhan Fitness Tracker & Diet Recommendation Engine

A production-ready, enterprise-grade fitness platform built with Django 5, featuring comprehensive workout tracking, nutrition monitoring, personalized recommendations, and advanced analytics.

## 🌟 Features

### Core Features
- **User Authentication**: JWT-based authentication with email verification, password reset, and session management
- **User Profiles**: Comprehensive profile management with fitness goals, BMI calculation, and activity levels
- **Workout Tracking**: Log exercises, track progress, and view detailed workout history
- **Diet Management**: Monitor daily calorie intake, track macronutrients, and maintain balanced nutrition
- **Smart Recommendations**: AI-powered personalized diet and workout plans based on user goals
- **Dashboard**: Interactive dashboard with real-time analytics and visualizations
- **Analytics**: Detailed reports with weekly/monthly trends and progress tracking
- **Goal Setting**: Set and track fitness goals with milestone monitoring
- **Activity Streaks**: Motivational streak tracking to encourage consistency

### Technical Features
- **Graceful Degradation**: System continues functioning even when individual components fail
- **Circuit Breaker Pattern**: Prevents cascading failures in recommendation engine
- **Database Reliability**: Automatic reconnection, retry logic, and connection pooling
- **Session Protection**: Redis-based session storage for reliability during outages
- **Comprehensive Caching**: Redis caching for improved performance
- **Structured Logging**: Detailed logging for monitoring and debugging
- **Security**: CSRF protection, XSS prevention, rate limiting, and secure cookies
- **REST API**: Full REST API with Django REST Framework
- **Docker Support**: Complete Docker configuration for easy deployment

## 🚀 Tech Stack

### Backend
- **Python 3.14+**
- **Django 5.0+**
- **Django REST Framework**
- **Celery** (for background tasks)
- **Redis** (for caching and sessions)
- **MySQL/SQLite** (database)

### Frontend
- **HTML5**
- **CSS3**
- **Bootstrap 5**
- **JavaScript ES6**
- **Chart.js** (for visualizations)

### DevOps
- **Docker**
- **Docker Compose**
- **Nginx**
- **Gunicorn**
- **Gevent**

## 📁 Project Structure

```
fitness_tracker/
├── apps/
│   ├── authentication/      # User authentication and JWT
│   ├── users/              # User profiles and settings
│   ├── workouts/           # Workout tracking
│   ├── diet/               # Nutrition management
│   ├── recommendations/    # AI-powered recommendations
│   ├── dashboard/          # User dashboard and goals
│   ├── analytics/          # Data processing and reports
│   └── core/               # Base models, middleware, utilities
├── templates/              # HTML templates
├── static/                 # Static files (CSS, JS)
├── fitness_tracker/        # Project configuration
├── manage.py
├── requirements.txt
├── docker-compose.yml
├── Dockerfile
└── README.md
```

## 🛠️ Installation

### Prerequisites
- Python 3.14+
- Docker and Docker Compose
- Redis
- MySQL (for production)

### Local Development Setup

1. **Clone the repository**
```bash
git clone <repository-url>
cd fitness-cursor-website
```

2. **Create virtual environment**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Configure environment variables**
```bash
cp .env.example .env
# Edit .env with your configuration
```

5. **Run migrations**
```bash
python manage.py makemigrations
python manage.py migrate
```

6. **Create superuser**
```bash
python manage.py createsuperuser
```

7. **Run development server**
```bash
python manage.py runserver
```

### Docker Setup

1. **Build and start containers**
```bash
docker-compose up -d
```

2. **Run migrations**
```bash
docker-compose exec web python manage.py migrate
```

3. **Create superuser**
```bash
docker-compose exec web python manage.py createsuperuser
```

4. **Access the application**
- Web: http://localhost:8000
- Admin: http://localhost:8000/admin

## 🔧 Configuration

### Environment Variables

Key environment variables in `.env`:

```env
DJANGO_SETTINGS_MODULE=fitness_tracker.settings.production
SECRET_KEY=your-secret-key-here
DEBUG=False
ALLOWED_HOSTS=localhost,127.0.0.1,yourdomain.com

# Database
DB_ENGINE=django.db.backends.mysql
DB_NAME=fitness_tracker
DB_USER=fitness_user
DB_PASSWORD=your-password
DB_HOST=mysql
DB_PORT=3306

# Redis
REDIS_HOST=redis
REDIS_PORT=6379

# Celery
CELERY_BROKER_URL=redis://redis:6379/0
CELERY_RESULT_BACKEND=redis://redis:6379/0

# Email
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-app-password
```

## 📊 Architecture

### Clean Architecture Layers

- **Presentation Layer**: Views, templates, API endpoints
- **Service Layer**: Business logic in service classes
- **Repository Layer**: Data access through Django ORM
- **Domain Layer**: Models and domain logic
- **Database Layer**: Database configuration and migrations

### Reliability Features

1. **Global Exception Middleware**: Catches all unhandled exceptions and shows friendly messages
2. **Graceful Degradation**: System continues working when components fail
3. **Database Reliability**: Auto-reconnection, retry logic, circuit breaker
4. **Session Protection**: Redis-based sessions survive temporary failures
5. **Caching**: Redis caching for performance and fallback data
6. **Maintenance Mode**: Graceful handling during maintenance periods

## 🔐 Security

- CSRF protection enabled
- XSS protection enabled
- SQL injection protection through ORM
- Secure cookies with HTTPOnly flag
- Rate limiting on API endpoints
- Strong password validation
- Email verification for new users
- Secure password reset tokens

## 🧪 Testing

### Run Tests

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=.

# Run specific app tests
pytest apps/authentication/tests.py
```

### Test Coverage

- Unit tests for service classes
- Integration tests for API endpoints
- Model tests for database operations
- Middleware tests for reliability features

## 📈 Monitoring & Logging

### Logging

Logs are stored in `/var/log/fitness_tracker/`:
- `app.log`: General application logs
- `error.log`: Error logs

### Health Check

Health check endpoint: `GET /health/`

Returns HTTP 200 if all services are healthy.

## 🚢 Deployment

### Production Deployment

1. **Configure production settings**
```env
DJANGO_SETTINGS_MODULE=fitness_tracker.settings.production
DEBUG=False
SECURE_SSL_REDIRECT=True
```

2. **Build Docker images**
```bash
docker-compose -f docker-compose.yml build
```

3. **Start production containers**
```bash
docker-compose -f docker-compose.yml up -d
```

4. **Configure Nginx**
- Update `nginx/nginx.conf` with your domain
- Add SSL certificates
- Configure HTTPS

5. **Run Celery workers**
```bash
docker-compose exec web celery -A fitness_tracker worker -l info
docker-compose exec web celery -A fitness_tracker beat -l info
```

## 📝 API Documentation

### Authentication Endpoints

- `POST /api/auth/register/` - Register new user
- `POST /api/auth/token/` - Obtain JWT token
- `POST /api/auth/token/refresh/` - Refresh JWT token
- `POST /api/auth/password/change/` - Change password
- `POST /api/auth/password/reset/` - Request password reset

### Workout Endpoints

- `GET /api/workouts/` - List workouts
- `POST /api/workouts/` - Create workout
- `GET /api/workouts/{id}/` - Get workout details
- `PUT /api/workouts/{id}/` - Update workout
- `DELETE /api/workouts/{id}/` - Delete workout
- `GET /api/workouts/summary/` - Get workout summary

### Diet Endpoints

- `GET /api/diet/meals/` - List meals
- `POST /api/diet/meals/` - Create meal
- `GET /api/diet/daily-nutrition/today/` - Get today's nutrition
- `POST /api/diet/water/log/` - Log water intake

### Dashboard Endpoints

- `GET /api/dashboard/summary/` - Get dashboard summary
- `GET /api/dashboard/streak/me/` - Get user streak
- `GET /api/dashboard/goals/active/` - Get active goals

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Create a Pull Request

## 📄 License

This project is licensed under the MIT License.

## 👤 Author

**Muhammad Ahmad Farhan**

## 🙏 Acknowledgments

- Django Team for the excellent framework
- Bootstrap for the UI framework
- Chart.js for visualizations
- The open-source community

## 📞 Support

For support, email support@fitnesstracker.com or create an issue in the repository.

---

**Note**: This is a production-ready application designed for commercial use. Ensure proper security configurations before deploying to production.
