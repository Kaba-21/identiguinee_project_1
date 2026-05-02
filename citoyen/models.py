from django.db import models
import hashlib
import json
from datetime import datetime

class NaissanceChain(models.Model):
    """Registre des naissances (blockchain simulée)"""
    numero_acte = models.CharField(max_length=50, unique=True)
    nom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)
    date_naissance = models.DateField()
    lieu_naissance = models.CharField(max_length=100)
    hash_blockchain = models.CharField(max_length=100, blank=True)
    
    def save(self, *args, **kwargs):
        # Générer un hash blockchain unique
        contenu = f"{self.numero_acte}{self.nom}{self.prenom}{self.date_naissance}"
        self.hash_blockchain = hashlib.sha256(contenu.encode()).hexdigest()[:16]
        super().save(*args, **kwargs)
    
    def __str__(self):
        return f"{self.numero_acte} - {self.nom} {self.prenom}"

class DemandeDocument(models.Model):
    """Demandes de documents des citoyens"""
    TYPES_DOCUMENT = [
        ('cni', 'Carte Nationale d\'Identité'),
        ('passeport', 'Passeport'),
        ('naissance', 'Acte de naissance'),
        ('livret', 'Livret de famille'),
    ]
    
    STATUTS = [
        ('en_attente', 'En attente'),
        ('verification', 'Vérification en cours'),
        ('delivre', 'Délivré'),
        ('rejete', 'Rejeté'),
    ]
    
    reference = models.CharField(max_length=50, unique=True)
    citoyen_nom = models.CharField(max_length=100)
    citoyen_prenom = models.CharField(max_length=100)
    type_document = models.CharField(max_length=20, choices=TYPES_DOCUMENT)
    numero_acte = models.CharField(max_length=50)
    statut = models.CharField(max_length=20, choices=STATUTS, default='en_attente')
    date_demande = models.DateTimeField(auto_now_add=True)
    date_delivrance = models.DateTimeField(null=True, blank=True)
    hash_blockchain = models.CharField(max_length=100, blank=True)
    document_fichier = models.FileField(upload_to='documents/', null=True, blank=True)
    
    def save(self, *args, **kwargs):
        if not self.reference:
            from datetime import datetime
            self.reference = f"GN-{datetime.now().year}-{datetime.now().strftime('%Y%m%d%H%M%S')}"
        if self.statut == 'delivre' and not self.hash_blockchain:
            contenu = f"{self.reference}{self.citoyen_nom}{self.citoyen_prenom}{self.date_demande}"
            self.hash_blockchain = hashlib.sha256(contenu.encode()).hexdigest()[:16]
        super().save(*args, **kwargs)
    
    def __str__(self):
        return f"{self.reference} - {self.citoyen_nom} {self.citoyen_prenom}"