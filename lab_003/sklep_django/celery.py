import os
from celery import Celery
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'sklep_django.settings')

app = Celery('sklep_django')
app.config_from_object('django.conf:settings', namespace='CELERY')
app.autodiscover_tasks()