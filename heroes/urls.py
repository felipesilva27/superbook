from django.http import HttpResponse
from django.urls import path
from . import views


def hello_heroes(request):
    return HttpResponse("Bem-vindo ao módulo Heroes!")



