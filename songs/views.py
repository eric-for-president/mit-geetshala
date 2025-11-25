#always remember that views
#are controller

from os import name
from django.http import HttpResponse
from django.shortcuts import render, get_object_or_404
def index(request):
    return HttpResponse("Welcome to the Songs App!")




# Temporary sample data
SONGS = [
    {"id": 1, "title": "Song One", "artist": "Artist A"},
    {"id": 2, "title": "Song Two", "artist": "Artist B"},
    {"id": 3, "title": "Song Three", "artist": "Artist C"},
]

def song_list(request):
    return render(request, "song_list.html", {"songs": SONGS})
    # return HttpResponse("List of songs will be displayed here!")


def song_detail(request, song_id):
     song = next((s for s in SONGS if s["id"] == song_id), None)
     if not song:
         return HttpResponse("Song not found", status=404)

     return render(request, "song_detail.html", {"song":"song","song_id": song_id,"name":"sample_song"})
    # return HttpResponse(f"THis is your song{song_id} detail!")
