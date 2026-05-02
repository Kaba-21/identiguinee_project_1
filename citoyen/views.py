from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json
from .models import NaissanceChain, DemandeDocument

def portail(request):
    """Portail citoyen IdentiGuinée"""
    return render(request, 'citoyen/portail.html')

def naissancechain(request):
    """Portail NaissanceChain (registre blockchain)"""
    return render(request, 'citoyen/naissancechain.html')

# API pour NaissanceChain (vérification des actes)
@csrf_exempt
def api_naissancechain_verifier(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        numreg = data.get('numreg', '')
        
        try:
            acte = NaissanceChain.objects.get(numero_acte=numreg)
            return JsonResponse({
                'trouve': True,
                'nom': acte.nom,
                'prenom': acte.prenom,
                'date_naissance': acte.date_naissance.strftime('%d %B %Y'),
                'lieu': acte.lieu_naissance,
                'hash': acte.hash_blockchain
            })
        except NaissanceChain.DoesNotExist:
            return JsonResponse({'trouve': False})
    
    return JsonResponse({'erreur': 'Méthode non autorisée'})

# API pour soumettre une demande depuis le portail
@csrf_exempt
def api_soumettre_demande(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        
        # Vérifier dans NaissanceChain
        try:
            acte = NaissanceChain.objects.get(numero_acte=data.get('numreg'))
            if acte.nom.lower() == data.get('nom').lower() and acte.prenom.lower() == data.get('prenom').lower():
                # Créer la demande
                demande = DemandeDocument.objects.create(
                    citoyen_nom=data.get('nom'),
                    citoyen_prenom=data.get('prenom'),
                    type_document=data.get('type', 'cni'),
                    numero_acte=data.get('numreg'),
                    statut='delivre'
                )
                return JsonResponse({
                    'success': True,
                    'reference': demande.reference,
                    'hash': demande.hash_blockchain,
                    'message': 'Document délivré avec succès'
                })
            else:
                return JsonResponse({
                    'success': False,
                    'message': 'Les informations ne correspondent pas au registre'
                })
        except NaissanceChain.DoesNotExist:
            return JsonResponse({
                'success': False,
                'message': 'Numéro d\'acte introuvable dans NaissanceChain'
            })
    
    return JsonResponse({'success': False, 'message': 'Erreur'})

# API pour récupérer les demandes d'un citoyen
def api_mes_demandes(request):
    # Pour la démo, on simule des demandes
    demandes = DemandeDocument.objects.all().order_by('-date_demande')[:10]
    data = []
    for d in demandes:
        data.append({
            'ref': d.reference,
            'nom': d.citoyen_nom,
            'prenom': d.citoyen_prenom,
            'type': d.type_document,
            'statut': d.statut,
            'date': d.date_demande.strftime('%d/%m/%Y'),
            'hash': d.hash_blockchain
        })
    return JsonResponse({'demandes': data})

# API pour vérifier un document par référence
def api_verifier_document(request, reference):
    try:
        demande = DemandeDocument.objects.get(reference=reference)
        if demande.statut == 'delivre':
            return JsonResponse({
                'valide': True,
                'nom': demande.citoyen_nom,
                'prenom': demande.citoyen_prenom,
                'type': demande.type_document,
                'date': demande.date_delivrance.strftime('%d/%m/%Y'),
                'hash': demande.hash_blockchain
            })
        else:
            return JsonResponse({'valide': False, 'message': 'Document non délivré'})
    except DemandeDocument.DoesNotExist:
        return JsonResponse({'valide': False, 'message': 'Document introuvable'})