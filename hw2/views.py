from django.http import HttpResponse
from django.shortcuts import render
# Create your views here.
def base(req):
    return render(req, 'base.html', {'text': 'Главная'})


def news(req):
    return render(req, 'base.html', {'text': 'Новости города'})

def managment(req):
    return render(req, 'base.html', {'text': 'Руководство города'})

def history(req):
    return render(req, 'base.html', {'text': 'История города'})

def h_people(req):
    return render(req, 'base.html', {'text': 'Известные люди города'})

def h_photos(req):
    return render(req, 'base.html', {'text': 'Исторические фотографии города'})