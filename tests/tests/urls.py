from django.contrib import admin
from django.urls import path

from . import views

urlpatterns = [
    path('form/<pk>/', views.form),
    path('admin/', admin.site.urls),
]
