import os

from celery import Celery
from django.conf import settings

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'app.settings')

# same name as the project root
app = Celery('app')

# load Django settings prefixed with CELERY_
app.config_from_object('django.conf:settings', namespace='CELERY')

# discover tasks in every installed app
app.autodiscover_tasks(lambda: settings.INSTALLED_APPS)


@app.task(bind=True)
def debug_task(self):
    print(f'Request: {self.request!r}')
