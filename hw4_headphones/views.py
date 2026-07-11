from django.shortcuts import render
from django.views import View
from django.http import HttpRequest, HttpResponse
# Create your views here.
models = {
    'budslive': 'информация о модели Samsung Galaxy Buds Live',
    'airpods': 'информация о модели Apple AirPods'
}
class HeadphoneView(View):
    def get(self, req: HttpRequest):
        model = req.GET.get('model')
        if model is None or model not in models.keys():
            return HttpResponse('Приложение о моделях наушников')
        else:
            return HttpResponse(models[model])

