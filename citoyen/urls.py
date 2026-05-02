from django.urls import path
from . import views

app_name = 'citoyen'

urlpatterns = [
    path('', views.portail, name='portail'),
    path('naissancechain/', views.naissancechain, name='naissancechain'),
    path('api/naissancechain/verifier/', views.api_naissancechain_verifier, name='api_naissancechain_verifier'),
    path('api/soumettre/', views.api_soumettre_demande, name='api_soumettre'),
    path('api/mes-demandes/', views.api_mes_demandes, name='api_mes_demandes'),
    path('api/verifier/<str:reference>/', views.api_verifier_document, name='api_verifier'),
]