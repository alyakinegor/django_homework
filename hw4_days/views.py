from django.shortcuts import render, redirect
from django.views import View
from django.http import HttpResponse
# Create your views here.

def main(req):
    return HttpResponse('Приложение про дни недели')
obj = {'monday': 'Понедельник', 'tuesday': 'Вторник', 'wednesday': 'Среда', 'thirsday': 'Четверг', 'friday': 'Пятница', 'saturday': 'Суббота', 'sunday': 'Воскресенье'}
class DayView(View):
    def get(self, req, day):
        if day in obj.keys():
            return HttpResponse(obj[day])
        return redirect('../')
