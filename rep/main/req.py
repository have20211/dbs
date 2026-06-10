# req.py
import os
import sys
import django

sys.path.append('E:\\python\\rep')

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'rep.settings')
django.setup()

from django.db import connection
def qwe():
    with connection.cursor() as cursor:
        cursor.execute("""
            SELECT COLUMN_NAME FROM INFORMATION_SCHEMA.COLUMNS WHERE TABLE_NAME = 'tp_AlcoDeclarationStates'
        """)
        tables = cursor.fetchall()
        



        print(tables)
        #print(f"Найдено таблиц: {len(tables)}\n")
        #for table in tables:
        #    print(table[1])
        #tp_AlcoDeclarationStates

def asasd():
    with connection.cursor() as cursor:
            cursor.execute("""
                SELECT * FROM tp_Accounts;
            """)
            tables = cursor.fetchall()

            print(tables)
