from django.contrib import admin

# Register your models here.

from .models import Products, Panier, Panier_product, Commande, Commande_items


class ProductsAdmin(admin.ModelAdmin):
        list_display = ('name', 'content','price','categorie' , 'stock' , 'date')
        list_filter = ('categorie',)
admin.site.register(Products, ProductsAdmin)
class PanierAdmin(admin.ModelAdmin):
        list_display = ("user" ,'created_at')

admin.site.register(Panier,PanierAdmin)
class PanierProductAdmin(admin.ModelAdmin):
        list_display = ()
        list_filter = ('quantite',)
admin.site.register(Panier_product,PanierProductAdmin)
class CommandeAdmin(admin.ModelAdmin):
        list_display = ('user' , 'created_at' ,'total')

admin.site.register(Commande ,CommandeAdmin)
class Commande_itemsAdmin(admin.ModelAdmin):
        list_display = ("commande" , "product" , 'price' ,'quantite' )

admin.site.register(Commande_items , Commande_itemsAdmin)
