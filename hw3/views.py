from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.views import View

top_of_books = [
    '1 книга в топе',
    '2 книга в топе',
    '3 книга в топе',
    '4 книга в топе',
    '5 книга в топе'
]
allowed_authors = [
            'Hemingway',
            'Shakespeare'
        ]
def main(req):
    return HttpResponse(f'Главная')

def books(req):
    return HttpResponse('Топ лучших книг')

class WritersView(View):
    def get(self, request, pk):
        if pk == 'Hemingway':
            return HttpResponse('Страница с информацией о Хемингуэе')
        elif pk == 'Shakespeare':
            return HttpResponse('Страница с информацией о Шекспире')

        else:
            return redirect('../')

class TopView(View):
    def get(self, req, id):
        for i in range(len(top_of_books)):
            if i+1 == id:
                return HttpResponse(top_of_books[i])
            
        return redirect('../books')
    
class BookView(View):
    def get(self, req, author, book):
        allowed_books = {
            'Hemingway': ['The_old_man_and_the_sea',
            'The_sun_also_rises'],
            'Shakespeare': ['Gamlet']
        }
        
        if author in allowed_authors:
            if book in allowed_books.get(author):
                return HttpResponse(f'Информация о книге {book} автора {author}')
            return redirect(f'../{author}')
        return redirect ('http://127.0.0.1:8000/hw3/writers')
    

class AuthorAndYearView(View):
    def get(self, req):
        allowed_years = {
            'Hemingway': [1926, 1940],
            'Shakespeare': [1600, 1610]
        }
        writers = req.GET.get('writers')
        year = req.GET.get('year')
        if writers is None or year is None:
            return HttpResponse('Писатели')
        year = int(year)
        if writers in allowed_authors:
            if year in allowed_years.get(writers):
                return HttpResponse(f'Страница с информацией о книгах, написанных {writers} в {year}')
            return redirect(f'../writers/{writers}')
        return redirect ('http://127.0.0.1:8000/hw3/writers')
        
        