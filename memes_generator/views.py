from django.shortcuts import render
import requests

def serve_index(request):
    url = 'https://api.imgflip.com/get_memes'
    response = requests.get(url)
    data = response.json()
    
    memes = data['data']['memes']
    
    return render(request, 'memes_generator/index.html', {'memes': memes})
