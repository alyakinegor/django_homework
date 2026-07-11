from . import views
from django.urls import path
urlpatterns = [
    path('', views.main),
    path('toyota/', views.toyota),
    path('honda/', views.honda),
    path('renault/', views.renault)
]