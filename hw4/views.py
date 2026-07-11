from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.views import View

def main(req):
    return HttpResponse("""
(Whoa-oh) and now im energized</br>
(Whoa-oh) im ready for a fight</br>
(Whoa-oh) im sick of being nice</br>
(Whoa-oh) light it up, light it up, light it up</br>
Got a rocket on my back""")

langs = {
    'fr': '(Whoa-oh) et maintenant je suis plein dénergie </br>(Whoa-oh) je suis prêt à me battre </br>(Whoa-oh) jen ai marre dêtre gentil </br>(Whoa-oh) allumez-le, allumez-le, allumez-le </br>Jai une fusée sur le dos',
    'de': '(Whoa-oh) und jetzt bin ich voller Energie </br>(Whoa-oh) ich bin bereit für den Kampf </br>(Whoa-oh) ich habe es satt, nett zu sein </br>(Whoa-oh) zünde es an, zünde es an, zünde es an </br>Ich habe eine Rakete auf dem Rücken',
    'es':  '(Whoa-oh) y ahora estoy lleno de energía </br>(Whoa-oh) estoy listo para pelear </br>(Whoa-oh) estoy harto de ser amable </br>(Whoa-oh) enciéndelo, enciéndelo, enciéndelo </br>Tengo un cohete en mi espalda'
}
class TranslateView(View):
    def get(self, req, lang):
        if lang in langs.keys():
            return HttpResponse(langs[lang])
        return redirect('/hw4')
