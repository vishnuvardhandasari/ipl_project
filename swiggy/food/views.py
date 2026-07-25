from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def biryani(request):
    return HttpResponse('i like biryani')
def rice(request):
    return HttpResponse('like')