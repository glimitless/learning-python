from django.http import HttpResponse;

def home(_req):
    return HttpResponse('Blue’s World is the home page.');