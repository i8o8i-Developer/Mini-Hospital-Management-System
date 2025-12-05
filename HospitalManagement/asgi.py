"""
ASGI Config For Hospital Management System
"""

import os
from django.core.asgi import get_asgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'HospitalManagement.settings')

application = get_asgi_application()
