from django.urls import path
from .views import (liste_products, ListeViewsProducts,
                    CreateViewsProducts, UpdateViewsProducts,
                    DeleteViewsProducts, DetailViewsProducts,
                    )
from .views import DashboardView
from . views import ajouter_panier_db, afficher_panier_db,sup_product ,mod_product
from .views import commande
urlpatterns = [

    path("products/" , liste_products , name ="liste_products"),
    path("liste/" , ListeViewsProducts.as_view() , name ="liste"),
    path("create/" , CreateViewsProducts.as_view() , name ="create"),
    path("update/<int:pk>/" , UpdateViewsProducts.as_view() , name ="update"),
    path("delete/<int:pk>/" , DeleteViewsProducts.as_view() , name ="delete"),
    path("detail/<int:pk>/" , DetailViewsProducts.as_view() , name ="detail"),
    #--------------------------------------------------------------------------------------
    path('dashboard/', DashboardView.as_view(), name='dashboard'),
    #------------------------------------------------------
    #gestions du apnier
    path("ajouter_panier_db/<int:pk>/",ajouter_panier_db , name = "ajouter_panier_db"  ),
    path("afficher_panier_db/",afficher_panier_db , name = "afficher_panier_db"  ),
    path("sup_product/<int:pk>/",sup_product , name = "sup_product"  ),
    path("mod_product/<int:pk>/",mod_product , name = "mod_product"  ),
    #----------------------------------------------------------------------------
    #gestion du commande
    path("commande/",commande , name = "commande"  ),


]




