
from django import forms
from .models import Employe
class EmployeForm(forms.ModelForm):
    class Meta:
        model = Employe
        fields = ['nom', 'email', 'poste', 'salaire']
        widgets = {
            'nom': forms.TextInput(attrs={'class': 'input  w-full', 'placeholder': 'nom'}),
            'email': forms.EmailInput(attrs={'class': 'input input-bordered w-full', 'placeholder': 'email'}),
            'poste': forms.TextInput(attrs={'class': 'input input-bordered w-full', 'placeholder': 'poste'}),
            'salaire': forms.NumberInput(attrs={'class': 'input input-bordered w-full', 'placeholder': 'salaire'})
        }