import os
import sys
import django
from django.db import connection
sys.path.append('E:\\python\\rep')
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'rep.settings')
django.setup()

def all_name():
        with connection.cursor() as cursor:
            cursor.execute("""
                SELECT TABLE_NAME 
                FROM INFORMATION_SCHEMA.TABLES 
                WHERE TABLE_TYPE = 'BASE TABLE'
                ORDER BY TABLE_NAME
            """)
            data = cursor.fetchall()
            a = [dat[0] for dat in data]
            
        return a

