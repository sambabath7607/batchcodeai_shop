from django.urls import path

from .views import home, a_propos, contact, ajouter_panier, afficher_panier, suprimer_product_panier ,modifier_quantite_product

urlpatterns = [

    path("" , home , name = "home"),
    path("a_propos/" , a_propos , name = "a_propos"),
    path("contact" , contact , name = "contact"),
    path("ajouter_panier/<int:pk>/", ajouter_panier, name="ajouter_panier"),
    #path("supprimer_article/<int:pk>/", supprimer_article, name="supprimer_article"),
    path("afficher_panier/", afficher_panier, name="afficher_panier"),
    path('suprimer_product_panier/<int:pk>/', suprimer_product_panier , name="suprimer_product_panier"),
    path('modifier_quantite_product/<int:pk>/', modifier_quantite_product , name="modifier_quantite_product"),


]