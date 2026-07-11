from django.contrib import admin
from django.urls import path, include
from . import views
urlpatterns = [
    path('', views.base),
    path('news/', views.news),
    path('managment/', views.managment),
    path('news/satisfaction', views.news),
    path('news/angie', views.news),
    path('news/wildhorses', views.news),
    path('history/', views.history),
    path('history/people', views.h_people),
    path('history/photos', views.h_photos)

]