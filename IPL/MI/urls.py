from django.urls import path
from MI.views import *
app_name='what is name'

urlpatterns = [
    path('captain/',captain,name='captain'),
    path('vice_captain/',vice_captain,name='vice_captain')
]