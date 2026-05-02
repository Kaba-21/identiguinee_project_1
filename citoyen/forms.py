from django import forms
from .models import DemandeDocument

class DemandeDocumentForm(forms.ModelForm):
    class Meta:
        model = DemandeDocument
        fields = ['citoyen_nom', 'citoyen_prenom', 'type_document', 'numero_acte']
        widgets = {
            'citoyen_nom': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ex: Diallo'}),
            'citoyen_prenom': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ex: Fatoumata'}),
            'type_document': forms.Select(attrs={'class': 'form-control'}),
            'numero_acte': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ex: ACT-2024-12345'}),
        }
        labels = {
            'citoyen_nom': 'Nom de famille',
            'citoyen_prenom': 'Prénom(s)',
            'type_document': 'Type de document',
            'numero_acte': 'Numéro d\'acte de naissance',
        }

class VerificationForm(forms.Form):
    reference = forms.CharField(
        max_length=50,
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ex: GN-2025-1234'})
    )

class RechercheActeForm(forms.Form):
    numero_acte = forms.CharField(
        max_length=50,
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ex: ACT-2024-12345'})
    )