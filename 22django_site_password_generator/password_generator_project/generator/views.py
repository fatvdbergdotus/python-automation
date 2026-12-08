from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def home(request):
    return render(request, 'generator/home.html', {'message': 'Welcome to the Password Generator!', 'url': '/generate/'})

def generate_password(request):
    thepassword = ""
    if 'length' in request.GET:
        length = int(request.GET['length'])
        import random, string
        characters = string.ascii_lowercase
        if 'include_uppercase' in request.GET:
            characters += string.ascii_uppercase
        if 'include_numbers' in request.GET:
            characters += string.digits
        if 'include_special' in request.GET:
            characters += string.punctuation
        thepassword = ''.join(random.choice(characters) for _ in range(length))
    return render(request, 'generator/password.html', {'password': thepassword})

def about(request):
    return render(request, 'generator/about.html')