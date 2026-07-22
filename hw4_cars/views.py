from django.shortcuts import render
from django.http import HttpResponse

def main(req):
    return HttpResponse('Главная')

def toyota(req):
    return HttpResponse('Тойота')

def honda(req):
    return HttpResponse('Хонда')

def renault(req):
    return HttpResponse('Рено')