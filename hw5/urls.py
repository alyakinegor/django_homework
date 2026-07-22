from .views import View1, View2, View3, View4
from django.urls import path
urlpatterns = [
    path('part1/', View1.as_view()),
    path('part2/', View2.as_view()),
    path('part3/', View3.as_view()),
    path('part4/', View4.as_view())

]