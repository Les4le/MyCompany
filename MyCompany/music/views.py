from django.shortcuts import render

# Create your views here.
from django.shortcuts import render
from .models import Artist, Album, Track


def index(request):
    artists = Artist.objects.all()
    albums = Album.objects.all()
    tracks = Track.objects.all()

    return render(request, 'music/index.html', {
        'artists': artists,
        'albums': albums,
        'tracks': tracks,
    })