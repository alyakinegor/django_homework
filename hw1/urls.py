from django.contrib import admin
from django.urls import path
from . import funcs

urlpatterns = [
    path('admin/', admin.site.urls),
    path('time/', funcs.data),
    path('', funcs.base),
    path('table/', funcs.table),
    path('day/', funcs.pr_day)
]