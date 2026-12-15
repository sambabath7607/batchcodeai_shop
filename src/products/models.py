from django.db import models
from django.contrib.auth.models import User


# Create your models here.

class Products(models.Model):
    user = models.ForeignKey(User ,on_delete=models.CASCADE,null=True,
    blank=True)
    name = models.CharField(max_length= 120)
    content = models.TextField()
    price = models.DecimalField(decimal_places=2 , max_digits=5)
    img = models.ImageField(upload_to='products/')
    categorie = models.CharField(max_length=230)
    stock = models.PositiveIntegerField(default=0)
    date = models.DateTimeField(auto_now_add=True)


class Panier(models.Model):
    user = models.OneToOneField(User , related_name="panier",on_delete=models.CASCADE,)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.user.username

class Panier_product(models.Model):
    panier = models.ForeignKey(Panier ,related_name="panier_product" , on_delete=models.CASCADE)
    product = models.ForeignKey(Products , on_delete=models.CASCADE)
    quantite = models.PositiveIntegerField()

class Commande(models.Model):
    user = models.ForeignKey(User ,related_name="commande" , on_delete=models.CASCADE)
    created_at  = models.DateTimeField(auto_now_add=True)
    statut = models.CharField(max_length=120)
    total = models.DecimalField(decimal_places=2 , max_digits=5 )
    def __str__(self):
        return f'{self.user.username}---------------------- {self.created_at}'

class Commande_items(models.Model):
    commande = models.ForeignKey(Commande , on_delete=models.CASCADE )
    product = models.ForeignKey(Products , on_delete=models.CASCADE)
    price = models.DecimalField(decimal_places=2 , max_digits=5)
    quantite = models.PositiveIntegerField()











