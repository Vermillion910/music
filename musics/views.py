from django.http import HttpResponse
from django.shortcuts import render

from musics.models import Artist

musics = Artist.objects.all()

def index(request):
    context = {"musics": musics}
    return render(request,'index.html',context)

def artist_page(request):
    context = {"musics": musics}
    return  render(request,'music.html',context)
def about(request):
    return HttpResponse("<h1>About</h1>")
def contact(request):
    return HttpResponse("<h1>Contact</h1>")


