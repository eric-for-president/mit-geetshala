from django.shortcuts import render
from django.http import HttpResponse

def custom_404_view(request, exception):
    return render(request,"404.html",status=404)
    # return HttpResponse("<h1>Custom 404 — trying to connect. Try other urls</h1>", status=404)
