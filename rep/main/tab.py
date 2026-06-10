import os
import sys
import django
from django.db import connection

sys.path.append('E:\\python\\rep')
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'rep.settings')
django.setup()

class Table():
    def __init__(self, nameTable):
        self.name = nameTable
        self.col = self.get_column()
        self.row = self.get_row(self.col)

    def debug(self):
        with connection.cursor() as cursor:
            query = f"SELECT TOP 100 dbo.f_MultiLanguageStringToStringByLanguage1({col[i]}, 25) FROM {self.name}"
            cursor.execute(query)
            rows = cursor.fetchall()
            
            converted_rows = []
            for row in rows:
                converted_row = []
                for value in row:
                    try:
                        converted_row.append(str(value) if value is not None else 'NULL')
                    except:
                        converted_row.append('Ошибка преобразования')
                converted_rows.append(converted_row)
            
            return converted_rows
        
    def get_column(self):
        with connection.cursor() as cursor:
            cursor.execute(f"""
                SELECT COLUMN_NAME FROM INFORMATION_SCHEMA.COLUMNS WHERE TABLE_NAME = '{self.name}'
            """)
            data = cursor.fetchall()
            a = [dat[0] for dat in data]
            return a
        
    def get_row(self, col):
        names = []
        for i in range(len(col)):
            with connection.cursor() as cursor:
                cursor.execute(f"""
                    SELECT TOP 100 dbo.f_MultiLanguageStringToStringByLanguage1({col[i]}, 25) FROM {self.name}
                """)
                lst = [row[0] for row in cursor.fetchall()]
                names.append(lst)
        new_lst = []
        for i in range(len(names[0])):
            data = []
            for p in range(len(names)):
                data.append(names[p][i])
            new_lst.append(data)
        return new_lst
        
    def ret(self):
        q = {
            'name': self.name,
            'column': self.col,
            'row': self.row
        }
        return q