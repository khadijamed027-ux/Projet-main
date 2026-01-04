from django.db import models
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError

class Ressource(models.Model):
    id_ressource = models.AutoField(primary_key=True)
    nom_ressource = models.CharField(max_length=100)
    type_ressource = models.CharField(max_length=50)
    montant = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    disponible = models.IntegerField(default=1)
    etat = models.CharField(max_length=20)  # nouveau
    class Meta:
        db_table = 'Ressource'
    
    def __str__(self):
        return f"{self.nom_ressource} ({self.type_ressource})"

class Reservation(models.Model):
    STATUT_CHOICES = [
        ('EN_ATTENTE', 'En attente'),
        ('CONFIRMEE', 'Confirmée'),
        ('ANNULEE', 'Annulée'),
    ]
    
    id_reservation = models.AutoField(primary_key=True)
    date_reservation = models.DateTimeField(auto_now_add=True)
    date_debut = models.DateField()
    date_fin = models.DateField()
    statut = models.CharField(max_length=20, choices=STATUT_CHOICES)
    id_ressource = models.ForeignKey(Ressource, on_delete=models.CASCADE, db_column='id_ressource')
    id_user = models.ForeignKey(User, on_delete=models.CASCADE, db_column='id_user')
    
    class Meta:
        db_table = 'Reservation'
    
    def clean(self):
        if self.date_fin and self.date_debut and self.date_fin < self.date_debut:
            raise ValidationError({'date_fin': 'La date de fin doit être postérieure ou égale à la date de début.'})
        if self.statut not in dict(self.STATUT_CHOICES):
            raise ValidationError({'statut': 'Statut invalide.'})

    def save(self, *args, **kwargs):
        self.clean()
        super().save(*args, **kwargs)
    
    @property
    def montant_total(self):
        if not self.date_debut or not self.date_fin or not self.id_ressource:
            return 0
        jours = (self.date_fin - self.date_debut).days
        if jours < 1:
            jours = 1
        return jours * float(self.id_ressource.montant)
    
    @property
    def duree_jours(self):
        if not self.date_debut or not self.date_fin:
            return 0
        return (self.date_fin - self.date_debut).days