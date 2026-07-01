from datetime import datetime, date, timedelta
from django.http import HttpResponse



def data(request):
    nw = datetime.now()

    res = datetime.strftime(nw, '%Y-%m-%d %H:%M')
    return HttpResponse(f"Текущая дата: {res}")

def base(request):
    return HttpResponse('Домашняя работа на 2.07.26')

def table(request):
    res = ''
    for el in range(1, 11):
        for j in range(1, 11):
            res += f'{el} * {j} = {el*j}<br/>'
        res += '<br/>'
    return HttpResponse(res)

def pr_day(request):
    first_day = date(datetime.now().year, 1, 1)
    n_day = first_day + timedelta(days=255)
    return HttpResponse(f'День программиста выпадает на {n_day.day}.{n_day.month}')


