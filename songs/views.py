from django.shortcuts import render
from django.http import HttpResponse

def index(request):
    return HttpResponse("Welcome to the Songs App!")

# Top 10 Songs Data (Hollywood, Bollywood, Nepali - Late 2025 Charts)
SONGS = [
    # Hollywood
    {"id": 1, "title": "The Fate Of Ophelia", "artist": "Taylor Swift", "category": "Hollywood"},
    {"id": 2, "title": "Golden", "artist": "HUNTR/X, EJAE, Audrey Nuna & REI AMI", "category": "Hollywood"},
    {"id": 3, "title": "Ordinary", "artist": "Alex Warren", "category": "Hollywood"},
    {"id": 4, "title": "Opalite", "artist": "Taylor Swift", "category": "Hollywood"},
    {"id": 5, "title": "Elizabeth Taylor", "artist": "Taylor Swift", "category": "Hollywood"},
    {"id": 6, "title": "Father Figure", "artist": "Taylor Swift", "category": "Hollywood"},
    {"id": 7, "title": "Daisies", "artist": "Justin Bieber", "category": "Hollywood"},
    {"id": 8, "title": "Man I Need", "artist": "Olivia Dean", "category": "Hollywood"},
    {"id": 9, "title": "I Got Better", "artist": "Morgan Wallen", "category": "Hollywood"},
    {"id": 10, "title": "Mutt", "artist": "Leon Thomas", "category": "Hollywood"},

    # Bollywood
    {"id": 11, "title": "Dhurandhar (Title Track)", "artist": "Arijit Singh", "category": "Bollywood"},
    {"id": 12, "title": "Tere Ishk Mein", "artist": "Sachet Tandon, Asees Kaur", "category": "Bollywood"},
    {"id": 13, "title": "Ul Jalool Ishq", "artist": "Various Artists", "category": "Bollywood"},
    {"id": 14, "title": "Tu Hain Toh Main Hoon", "artist": "Arijit Singh", "category": "Bollywood"},
    {"id": 15, "title": "Uyi Amma", "artist": "Amit Trivedi, Madhubanti Bagchi", "category": "Bollywood"},
    {"id": 16, "title": "Laal Pari", "artist": "Yo Yo Honey Singh", "category": "Bollywood"},
    {"id": 17, "title": "Pyaar Aata Hai", "artist": "Shreya Ghoshal", "category": "Bollywood"},
    {"id": 18, "title": "Maniac", "artist": "Yo Yo Honey Singh", "category": "Bollywood"},
    {"id": 19, "title": "Aaya Re Toofan", "artist": "A.R. Rahman", "category": "Bollywood"},
    {"id": 20, "title": "Jaane Tu", "artist": "A.R. Rahman, Arijit Singh", "category": "Bollywood"},

    # Nepali
    {"id": 21, "title": "Kahani Yo Prem Geet Ko", "artist": "Various Artists", "category": "Nepali"},
    {"id": 22, "title": "Timi Bina Mandaina Yo Mann", "artist": "Various Artists", "category": "Nepali"},
    {"id": 23, "title": "Ma Gaudina Aba Geet Gajal", "artist": "Various Artists", "category": "Nepali"},
    {"id": 24, "title": "Jani Najani Maya", "artist": "Various Artists", "category": "Nepali"},
    {"id": 25, "title": "Kasto Mitho", "artist": "Various Artists", "category": "Nepali"},
    {"id": 26, "title": "Jaba Sanjha Parchha", "artist": "Various Artists", "category": "Nepali"},
    {"id": 27, "title": "Timi Samu", "artist": "Various Artists", "category": "Nepali"},
    {"id": 28, "title": "Prem Diwash", "artist": "Various Artists", "category": "Nepali"},
    {"id": 29, "title": "Jaba Jaba Timro Saath", "artist": "Various Artists", "category": "Nepali"},
    {"id": 30, "title": "Sakhiye", "artist": "Various Artists", "category": "Nepali"},
]

def song_list(request):
    """View to display the list of all songs."""
    return render(request, "song_list.html", {"songs": SONGS})

def song_detail(request, song_id):
    """View to display details of a specific song."""
    # Find the song by ID
    song = next((s for s in SONGS if s["id"] == song_id), None)
    
    if not song:
        return HttpResponse("Song not found", status=404)

    return render(request, "song_detail.html", {"song": song})