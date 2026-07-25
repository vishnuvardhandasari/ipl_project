from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def captain(request):
    return HttpResponse('hardik')

def vice_captain(request):
    return HttpResponse('rohit')
