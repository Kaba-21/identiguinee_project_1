from django.shortcuts import render
from django.contrib.admin.views.decorators import staff_member_required
from citoyen.models import DemandeDocument, NaissanceChain
from django.db.models import Count, Q
from datetime import datetime, timedelta

@staff_member_required
def dashboard(request):
    """Dashboard administrateur"""
    
    # Statistiques
    total_demandes = DemandeDocument.objects.count()
    total_delivres = DemandeDocument.objects.filter(statut='delivre').count()
    total_rejetes = DemandeDocument.objects.filter(statut='rejete').count()
    taux_succes = (total_delivres / total_demandes * 100) if total_demandes > 0 else 0
    
    # Demandes récentes
    demandes_recentes = DemandeDocument.objects.all().order_by('-date_demande')[:20]
    
    # Statistiques par type de document
    stats_par_type = DemandeDocument.objects.values('type_document').annotate(
        count=Count('id')
    )
    
    # Actes dans NaissanceChain
    actes_chain = NaissanceChain.objects.count()
    
    context = {
        'total_demandes': total_demandes,
        'total_delivres': total_delivres,
        'total_rejetes': total_rejetes,
        'taux_succes': round(taux_succes, 1),
        'demandes_recentes': demandes_recentes,
        'stats_par_type': stats_par_type,
        'actes_chain': actes_chain,
    }
    
    return render(request, 'administration/dashboard.html', context)