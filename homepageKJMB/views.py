from django.shortcuts import render


def homepage_view(request):
    return render(request, "homepage.html")

def loginpage_view(request):
    return render(request, "loginpage.html")

def contactpage_view(request):
    return render(request, "contactpage.html")

def aboutpage_view(request):
    return render(request, "aboutpage.html")