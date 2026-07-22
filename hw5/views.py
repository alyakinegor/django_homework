from django.shortcuts import render, redirect
from django.views import View
from django.http import HttpResponse, HttpRequest
from .forms import AnketForm
from datetime import datetime, timedelta, date
class View1(View):
    admins = [
    'admin|admin'
    ]

    users = [
        'user1|user',
        'user2|user',
        'user3|user'
    ]
    template_name = 'hw5/task1.html'
    def get(self, request):
        return render(request, self.template_name, {'text': ''})
    
    def post(self, request):
        login = request.POST.get('login')
        password = request.POST.get('password')
        check = login + '|' + password
        if check in self.admins:
            return render(request, self.template_name, {'text': 'Админ, здравствуйте!'})  
        elif check in self.users:
            return render(request, self.template_name, {'text': 'Пользователь, здравствуйте!'})
        else:
            return render(request, self.template_name, {'text': 'Неккоректные данные авторизации'})
        

class View2(View):
    template_name = 'hw5/task2.html'
    def get(self, request):
        return render(request, self.template_name, {'result': ''})
    
    def post(self, request):
        try:
            n1 = int(request.POST.get('n_1'))
            n2 = int(request.POST.get('n_2'))
            n3 = int(request.POST.get('n_3'))
            if request.POST.get('max') == 'on':
                res = max(n1, n2, n3)
            elif request.POST.get('min') == 'on':
                res = min(n1, n2, n3)
            elif request.POST.get('avg') == 'on':
                res = sum([n1, n2, n3]) / 3

            return render(request, self.template_name, {'result': res})
        except ValueError:
            return render(request, self.template_name, {'result': 'Введите 3 числа!'})
       

class View3(View):
    def get(self, request):
        form = AnketForm()
        return render(request, 'hw5/task3.html', context={'form': form})
    
    def post(self, request):
        form = AnketForm(request.POST)
        if form.is_valid():
            data = form.cleaned_data

            return HttpResponse(f"""
Имя: {data['name']}<br/>
Фамилия: {data['surname']}<br/>
Возраст: {data['age']}<br/>
Email: {data['email']}<br/>
Пол: {data['gender']}<br/>
Адрес: {data['adress']}<br/>
Включены уведомления: {data['is_agree']}<br/>

""")
        
class View4(View):
    def get(self, request):
        return render(request, 'hw5/task4.html')
    def post(self, request: HttpRequest):
        year = datetime.strptime(request.POST.get('year'), '%Y').date()
        first_day = date(year.year, 1, 1)
        n_day = first_day + timedelta(days=255)
        return HttpResponse(f'День программиста выпадает на {n_day.day}.{n_day.month}')
