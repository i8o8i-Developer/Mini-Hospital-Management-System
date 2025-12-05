"""
WSGI Config For Hospital Management System
"""

import os
from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'HospitalManagement.settings')

application = get_wsgi_application()
