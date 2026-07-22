from . import views
from django.urls import path, include

urlpatterns = [
    path('', views.main),
    path('<str:lang>/', views.TranslateView.as_view()),


]


