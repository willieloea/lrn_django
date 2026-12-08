from django.shortcuts import render
from django.http import HttpResponse

def index(request):
    # HTTP request in, HTTP response out
    return HttpResponse("Hello, world. You're at the polls index.")

