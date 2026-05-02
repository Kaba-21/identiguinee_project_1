import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'identiguinee.settings')
django.setup()

from citoyen.models import NaissanceChain
from datetime import date

# Supprimer les anciennes données
NaissanceChain.objects.all().delete()

# Données conformes à NaissanceChain
actes = [
    {'numero_acte': 'GN-CNK-1995-00482', 'nom': 'Diallo', 'prenom': 'Fatoumata', 'date_naissance': date(1995, 3, 12), 'lieu_naissance': 'Conakry'},
    {'numero_acte': 'GN-KIN-2001-01234', 'nom': 'Camara', 'prenom': 'Mamadou', 'date_naissance': date(2001, 7, 22), 'lieu_naissance': 'Kindia'},
    {'numero_acte': 'GN-LAB-1988-00891', 'nom': 'Bah', 'prenom': 'Aissatou', 'date_naissance': date(1988, 11, 5), 'lieu_naissance': 'Labé'},
    {'numero_acte': 'GN-CNK-2003-02156', 'nom': 'Kouyaté', 'prenom': 'Ibrahim', 'date_naissance': date(2003, 1, 30), 'lieu_naissance': 'Conakry'},
    {'numero_acte': 'GN-NZE-1978-00234', 'nom': 'Kourouma', 'prenom': 'Sékou', 'date_naissance': date(1978, 4, 18), 'lieu_naissance': "N'Zérékoré"},
    {'numero_acte': 'GN-KAN-2005-03891', 'nom': 'Traoré', 'prenom': 'Mariama', 'date_naissance': date(2005, 1, 3), 'lieu_naissance': 'Kankan'},
]

for acte in actes:
    NaissanceChain.objects.create(**acte)

print(f"✅ {NaissanceChain.objects.count()} actes ajoutés à NaissanceChain")