from django.contrib import admin
from django.urls import path
from musics import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.index, name='home'),           # Главная страница
    path('about/', views.about, name='about'),    # Страница "О нас"
    path('artist/', views.artist_page, name='artist'),  # Страница артистов
    path('contact/', views.contact, name='contact'),    # Контакты
]