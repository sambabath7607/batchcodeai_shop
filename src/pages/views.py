
from django.shortcuts import render, redirect, get_object_or_404

from products.models import Products


# Create your views here.
def home(request):
    listeProducts = Products.objects.all()
    return render(request, "home.html", {"listeProducts": listeProducts})

def a_propos(request):
    return render(request, 'a_propos.html')

def contact(request):
    return render(request, 'contact.html')

def ajouter_panier(request ,pk) :
    product = get_object_or_404(Products,pk=pk)
    panier = request.session.get("panier" , {})
    if str(pk) in panier :
        panier[str(pk)]['quantite'] +=1
    else :
        panier[str(pk)] = {
                                'name' : product.name,
                                'prix' :float( product.price),
                                'quantite' : 1 ,
                                "img"  : product.img.url if product.img.url else "",
                    }
    request.session['panier'] = panier
    return redirect('afficher_panier')


def afficher_panier(request):
    panier = request.session.get("panier") or {} # correction de cette ligne

# METTRE LE TOTAL DANS LE DICTIONNAIRE DE SESSION
    nbre_total = 0
    montant_a_payer = 0
    for cle  , values in panier.items():
        nbre_total += values['quantite']
        montant_a_payer += (values['prix']) * values['quantite']
# le montant à payer pour les produits du panier


    return render(request,'afficher_panier.html' ,

                  {"panier" : panier, 'total':nbre_total ,'montant_a_payer': montant_a_payer})

def suprimer_product_panier(request,pk):
    panier = request.session.get("panier")
    if str(pk) in panier :
        del panier[str(pk)]
    request.session['panier'] = panier
    return redirect('afficher_panier')

def modifier_quantite_product(request , pk ):
    panier = request.session.get("panier")
    pk = str(pk)
    if request.method =="POST":
        if 'plus'  in request.POST:
            panier[pk]['quantite'] +=1
        if 'moins'  in request.POST:
            panier[pk]['quantite'] -= 1
            if panier[pk]['quantite'] <1 :
                panier[pk]['quantite'] = 1
    request.session["panier"] = panier
    return redirect('afficher_panier')

def sup_panier(request):
    if 'panier' in request.session:
        request.session['panier'] = {}

    return redirect('afficher_panier')

