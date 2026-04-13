from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    # Kosongkan '' agar ProjectHafiz jadi halaman utama
    path('', include('ProjectHafiz.urls')), 
]