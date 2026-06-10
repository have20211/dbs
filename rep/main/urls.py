from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('update-name/', views.update_name, name='update_name'),
]