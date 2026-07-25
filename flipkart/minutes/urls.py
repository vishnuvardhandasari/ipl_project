from django.urls import path
from minutes.views import *

urlpatterns = [
    path('handwash/',handwash,name='handwash'),
    path('liquid_detergent/',liquid_detergent,name='liquid_detergent')
]