from django.http import HttpResponse 
from django.shortcuts import render

def aboutUs(request):
    return HttpResponse("about page")

def home(request):
    data = {
        "title":"myweb",
        "list":["python","javascript","c"],
        "address":"kolar road bhopal",
        "arr":[2,3,5,6,1,4]
    }
    return render(request,"myweb.html",data)

def menu(request):
    return HttpResponse("Menu page")

def help(request):
    return HttpResponse("help page")