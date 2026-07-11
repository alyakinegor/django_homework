

from django.urls import path
from . import views
urlpatterns = [
    path('', views.HeadphoneView.as_view())
]