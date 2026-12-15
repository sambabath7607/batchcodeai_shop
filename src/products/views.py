
from django.contrib.auth.mixins import LoginRequiredMixin
from django.http import HttpResponseRedirect
from django.shortcuts import render, get_object_or_404, redirect
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView, DetailView, TemplateView
# Create your views here.
from django.shortcuts import render
from django.db.models import Count, F

from .forms import CreateForm
from .models import Products, Panier_product, Panier
from .models import Commande ,Commande_items


def liste_products(request):
    products = Products.objects.all()
    return render(request, "products.html", {"products": products})


#CRUD

class ListeViewsProducts(LoginRequiredMixin,ListView):
    model = Products
    template_name ='products.html'
    context_object_name ='listeProducts'
    def get_queryset(self):
        query_set =  super().get_queryset()
        categorie_rechercher = self.request.GET.get("q" , "")
        if categorie_rechercher:
            query_set = query_set.filter(categorie__icontains=categorie_rechercher)
        return query_set
    def get_context_data(self ,*args ,  **kwargs ,  ):
        context = super().get_context_data(*args , **kwargs , )
        context['categorie_rechercher'] = self.request.GET.get("q" , "")
        return context

    def get_queryset(self):
        return Products.objects.filter(user=self.request.user)



class CreateViewsProducts(CreateView):
    template_name ='create.html'
    model = Products
    fields = ['name', 'content', 'price' , 'img', 'categorie', 'stock']
    success_url = reverse_lazy('liste')
    def form_valid(self, form):
        form.instance.user = self.request.user
        return  super().form_valid(form)




class UpdateViewsProducts(UpdateView):
    template_name = 'update.html'
    model = Products
    fields = ['name', 'content', 'price' , 'img', 'categorie', 'stock']
    pk_url_kwarg = 'pk'
    success_url = reverse_lazy('liste')

class DeleteViewsProducts(DeleteView):
    model = Products
    template_name = 'delete.html'
    success_url = reverse_lazy('liste')
class DetailViewsProducts(DetailView):
    model= Products
    template_name = 'detail.html'
#--------------------------------------------------------------------------------------------------------------


class DashboardView(LoginRequiredMixin, TemplateView):
    template_name = 'dashboard.html'
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        user = self.request.user

        # Produits de l'utilisateur
        user_products = Products.objects.filter(user=user)

        # Statistiques
        context['total_products'] = user_products.count()
        context['out_of_stock'] = user_products.filter(stock=0).count()
        context['recent_products'] = user_products.order_by('-date')[:5]

        # Produits par caté
        categories = (
            user_products.values('categorie')
            .order_by('categorie')
            .annotate(total=Count('categorie'))
        )
        max_total = max((c['total'] for c in categories), default=1)
        for cat in categories:
            cat['percent'] = round(cat['total'] / max_total * 100)
        context['categories_count'] = categories

        return context

#--------------------------------------------------------------------------------------------------------------
# la gestions du panier
# Ajouter un ele au papier
def ajouter_panier_db(request, pk):
    user = request.user
    # recuperer l object
    product = Products.objects.get(pk=pk)
    #recuperer le panier ou creer  la methode get_or_create
    panier, create = Panier.objects.get_or_create(user=user)
    #recuperer les eles du panier ou creer si y a pas de eles
    #si le produit existe on aug_ la quantite si on met 1
    panier_product , panier_product_create = Panier_product.objects.get_or_create(product=product,
                                                   panier = panier,
                                                    defaults = {"quantite" : 1})
    if panier_product_create :
        panier_product.quantite = 1
    else :
        panier_product.quantite+=1
    panier_product.save()
    return redirect("afficher_panier_db")

#vieuw permet d afficher le panier

def  afficher_panier_db(request):
    user = request.user
    #recuperons les eles du  context
    #le panier
    panier, _ = Panier.objects.get_or_create(user=user)
    #les eles du panier
    panier_product = panier.panier_product.all()

    #le nbre total  de produit ds panier
    product_total = 0
    montant_a_payer = 0
    if panier_product:

        for ele in panier_product:
            product_total += ele.quantite
            montant_a_payer += ele.quantite * float(ele.product.price)

    return render(request ,  "aff_panier.html",
                  {"panier":panier ,
                        "panier_product" : panier_product,
                        "product_total":product_total,
                        "montant_a_payer":montant_a_payer,
                   })

#vue permet de suprimer un produit

def sup_product(request,pk):
    user = request.user

    panier = Panier.objects.get(user = user)
    panier_product = Panier_product.objects.get( pk = pk , panier = panier,)
    panier_product.delete()
    return  redirect("afficher_panier_db")

def mod_product(request,pk):
    user = request.user
    product = Products.objects.get(pk=pk)
    panier = Panier.objects.get(user = user)
    panier_product = Panier_product.objects.get(panier = panier,
                                               product = product)
    if request.method =="POST":
        if "plus" in request.POST:
            panier_product.quantite  +=1
        if "moins" in request.POST:
            panier_product.quantite =-1
            if panier_product.quantite <1:
                panier_product.quantite = 1
    panier_product.save()

    return  redirect("afficher_panier_db")


#--------------------------------------------------------------
#gestion de commande

def commande(request):
    user = request.user
    panier  = Panier.objects.get(user = user)
    panier_items =  panier.panier_product.all()
    # creation
    commande = Commande.objects.create(
        user = user ,
        statut = 'entente',
        total = 0
    )
    # commande_items

    if panier_items.exists() :
        for ele  in panier_items :
            commande_items  = Commande_items.objects.create(
                commande = commande,
                product = ele.product ,
                price  = ele.product.price,
                quantite = ele.quantite

            )
    else :
        return redirect('afficher_panier_db')


    total = 0

    for ele in panier_items:
        total+= float(ele.product.price) * ele.quantite

    commande.total = total
    commande.save()
    commande_items = commande.commande_items_set.all()
    panier_items.delete()
    return render(request , "commande.html", {'panier' : panier ,
                                                                    "panier_items" :panier_items,
                                                                        'commande' : commande ,
                                                                        'commande_items' : commande_items})



