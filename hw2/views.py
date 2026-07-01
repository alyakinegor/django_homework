from django.http import HttpResponse

# Create your views here.
def base(req):
    return HttpResponse('Главная')


def news(req):
    return HttpResponse('Новости города')

def managment(req):
    return HttpResponse('Руководство города')

