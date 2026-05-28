from django import forms

class CheckoutForm(forms.Form):
    full_name = forms.CharField(max_length=100)
    address = forms.CharField(widget=forms.Textarea)
    phone = forms.CharField(max_length=15)

    payment_method = forms.ChoiceField(
        choices=[
            ('COD', 'Cash on Delivery'),
            ('CARD', 'Dummy Card'),
        ],
        widget=forms.RadioSelect
    )

from django import forms
from .models import ProductRating

class ProductRatingForm(forms.ModelForm):
    rating = forms.ChoiceField(
        choices=[(i, "⭐" * i) for i in range(1, 6)],
        widget=forms.RadioSelect
    )

    class Meta:
        model = ProductRating
        fields = ['rating', 'review']
