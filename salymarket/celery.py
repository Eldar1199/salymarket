from __future__ import absolute_import, unicode_literals
import os
from celery import Celery


os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'salymarket.settings')


app = Celery('marketplace')



app.conf.broker_url = 'redis://localhost:6379/0'


app.conf.result_backend = 'redis://localhost:6379/1'


app.autodiscover_tasks()