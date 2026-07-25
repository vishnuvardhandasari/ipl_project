from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def handwash(request):
    return HttpResponse('15 min reach to room')
def liquid_detergent(request):
    return HttpResponse('15 min reach to room')
