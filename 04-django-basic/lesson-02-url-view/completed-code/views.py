from django.http import HttpResponse


def home(request):
    return HttpResponse("Welcome to School Blog")


def about(request):
    return HttpResponse("About School Blog")
