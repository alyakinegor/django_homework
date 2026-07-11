from . import views
from django.urls import path
urlpatterns = [
    path('', views.main),
    path('<str:day>/', views.DayView.as_view())
]