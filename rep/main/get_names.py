from django.db import connection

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
