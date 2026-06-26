"""
Celery configuration for Farhan Fitness Tracker.
"""

import os
from celery import Celery
from celery.schedules import crontab

# Set default Django settings
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'fitness_tracker.settings.production')

app = Celery('fitness_tracker')

# Load configuration from Django settings
app.config_from_object('django.conf:settings', namespace='CELERY')

# Auto-discover tasks in all registered apps
app.autodiscover_tasks()

# Celery beat schedule
app.conf.beat_schedule = {
    # Update user streaks daily at midnight
    'update-user-streaks': {
        'task': 'dashboard.tasks.update_user_streaks',
        'schedule': crontab(hour=0, minute=0),
    },
    
    # Generate weekly reports every Sunday at midnight
    'generate-weekly-reports': {
        'task': 'analytics.tasks.generate_weekly_reports',
        'schedule': crontab(hour=0, minute=0, day_of_week=0),
    },
    
    # Generate monthly reports on the 1st of each month at midnight
    'generate-monthly-reports': {
        'task': 'analytics.tasks.generate_monthly_reports',
        'schedule': crontab(hour=0, minute=0, day_of_month=1),
    },
    
    # Clean up old activity logs (older than 90 days)
    'cleanup-old-logs': {
        'task': 'core.tasks.cleanup_old_logs',
        'schedule': crontab(hour=2, minute=0),
    },
    
    # Send daily summary emails to users
    'send-daily-summaries': {
        'task': 'notifications.tasks.send_daily_summaries',
        'schedule': crontab(hour=8, minute=0),
    },
}


@app.task(bind=True, ignore_result=True)
def debug_task(self):
    """Debug task for testing Celery."""
    print(f'Request: {self.request!r}')


if __name__ == '__main__':
    app.start()
