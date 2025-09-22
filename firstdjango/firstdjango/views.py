from django.http import HttpResponse
from django.shortcuts import render

def index(request):
    return render(request, 'index.html')

def about(request):
    return HttpResponse("This is about page.")

# function with parameters
def search(request, keyword, page):
    return HttpResponse(f'Searching for {keyword} on page {page}.')

# function with query string
def maps(request):
    type = request.GET.get('type', 'hybird')
    lat = request.GET.get('lat', '13.747')
    lon = request.GET.get('lon', '100.493026')
    zoom = request.GET.get('z', '11')
    return HttpResponse(f'Map type={type}<br/>\
                        Location:{lat},{lon}<br/>\
                            Zoom={zoom}')