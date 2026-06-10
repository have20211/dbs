# urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('update-name/', views.update_name, name='update_name'),
    path('execute-sql/', views.execute_sql, name='execute_sql'),
]