from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def captain(request):
    return HttpResponse('parag')

def vice_captain(request):
    return HttpResponse('jadeja')
