from django import forms

from products.models import Products


class CreateForm(forms.ModelForm):
    class Meta :
        model = Products
        fields = ['name' , 'content', 'price' ,"img", 'categorie', 'stock']




