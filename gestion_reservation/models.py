from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
# ========================
# UTILISATEUR (Oracle)
# ========================
class Utilisateur(models.Model):
    id_user = models.IntegerField(primary_key=True)
    nom = models.CharField(max_length=50)
    prenom = models.CharField(max_length=50)
    email = models.EmailField()
    role = models.CharField(max_length=20)

    class Meta:
        managed = False
        db_table = 'UTILISATEUR'

    def __str__(self):
        return f"{self.nom} {self.prenom}"


# ========================
# RESSOURCE
# ========================
class Ressource(models.Model):
    id_ressource = models.IntegerField(primary_key=True)
    nom_ressource = models.CharField(max_length=100)
    type_ressource = models.CharField(max_length=50)
    etat = models.CharField(max_length=20)
    disponible = models.IntegerField()
    montant = models.DecimalField(max_digits=10, decimal_places=2)

    class Meta:
        managed = False
        db_table = 'RESSOURCE'

    def __str__(self):
        return self.nom_ressource


# ========================
# RESERVATION
# ========================
from django.db import models
from django.contrib.auth.models import User

from django.db import models

class Reservation(models.Model):

    STATUT_CHOICES = [
        ('EN_ATTENTE', 'En attente'),
        ('CONFIRMEE', 'Confirmée'),
        ('ANNULEE', 'Annulée'),
    ]

    id_reservation = models.AutoField(primary_key=True)

    id_user = models.ForeignKey(
        User,       # Utiliser votre modèle Utilisateur Oracle
        on_delete=models.CASCADE,
        related_name='reservations',
        db_column='ID_USER'  # <-- correspond au nom exact dans Oracle
    )

    id_ressource = models.ForeignKey(
        'Ressource',
        on_delete=models.CASCADE,
        related_name='reservations',
        db_column='ID_RESSOURCE'  # <-- nom exact dans Oracle
    )
    date_reservation = models.DateTimeField(default=timezone.now)

    date_debut = models.DateField()
    date_fin = models.DateField()

    statut = models.CharField(
        max_length=20,
        choices=STATUT_CHOICES,
        default='EN_ATTENTE'
    )

    class Meta:
        db_table = "RESERVATION"  # nom exact de la table Oracle
        managed = False  # si vous ne voulez pas que Django essaie de recréer la table

    def __str__(self):
        return f"Reservation {self.id_reservation}"

    @property
    def montant_total(self):
        if self.id_ressource and self.date_debut and self.date_fin:
            duree = (self.date_fin - self.date_debut).days + 1
            return self.id_ressource.montant * duree
        return 0

    def duree(self):
        return (self.date_fin - self.date_debut).days

        
    @property
    def montant_total(self):
        if self.id_ressource and self.date_debut and self.date_fin:
            duree = (self.date_fin - self.date_debut).days + 1
            return self.id_ressource.montant * duree
        return 0


    def duree(self):
        return (self.date_fin - self.date_debut).days