from django.http import HttpResponse

def accueil(request):
    return HttpResponse("bonjours")