from django.urls import path, include
from . import views
urlpatterns = [
    path('', views.main),
    path('writers/', views.AuthorAndYearView.as_view()),
    path('books/', views.books),
    path('writers/<str:pk>/', views.WritersView.as_view()),
    path('books/<int:id>', views.TopView.as_view()),
    path('writers/<str:author>/<str:book>', views.BookView.as_view()),
]
