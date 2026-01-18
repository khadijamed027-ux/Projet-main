from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from django.contrib.auth.models import User
from gestion_reservation.models import Reservation, Ressource
from django.db.models import Sum, Count
from datetime import date


# Vérifie si c'est un superuser (admin)
def admin_required(view_func):
    return user_passes_test(lambda u: u.is_superuser, login_url='admin_reservation:admin_login')(view_func)

# Connexion admin
def admin_login(request):
    if request.user.is_authenticated and request.user.is_superuser:
        return redirect('admin_reservation:admin_dashboard')

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user and user.is_superuser:
            login(request, user)
            return redirect('admin_reservation:admin_dashboard')
        else:
            messages.error(request, "Identifiants invalides ou vous n'êtes pas admin.")
    
    return render(request, 'admin_reservation/login.html')

# Dashboard admin
@admin_required
def admin_dashboard(request):
    total_reservations = Reservation.objects.count()
    reservations_confirmees = Reservation.objects.filter(statut='CONFIRMEE').count()
    reservations_en_attente = Reservation.objects.filter(statut='EN_ATTENTE').count()
    total_montant = sum(r.montant_total for r in Reservation.objects.all())
    ressources_disponibles = Ressource.objects.filter(disponible=1).count()
    
    context = {
        'total_reservations': total_reservations,
        'reservations_confirmees': reservations_confirmees,
        'reservations_en_attente': reservations_en_attente,
        'total_montant': total_montant,
        'ressources_disponibles': ressources_disponibles
    }
    return render(request, 'admin_reservation/dashboard.html', context)

# Consulter toutes les réservations
@admin_required
def admin_reservations(request):
    reservations = Reservation.objects.select_related('id_ressource', 'id_user').all()
    return render(request, 'admin_reservation/reservations.html', {'reservations': reservations})

# Valider une réservation
@admin_required
def valider_reservation(request, reservation_id):
    reservation = get_object_or_404(Reservation, id_reservation=reservation_id)
    reservation.statut = 'CONFIRMEE'
    reservation.id_ressource.disponible = 0
    reservation.id_ressource.save()
    reservation.save()
    messages.success(request, f"Réservation {reservation.id_reservation} confirmée.")
    return redirect('admin_reservation:admin_reservations')

# Refuser une réservation
@admin_required
def refuser_reservation(request, reservation_id):
    reservation = get_object_or_404(Reservation, id_reservation=reservation_id)
    reservation.statut = 'ANNULEE'
    reservation.save()
    messages.success(request, f"Réservation {reservation.id_reservation} annulée.")
    return redirect('admin_reservation:admin_reservations')

# Gérer les ressources
@admin_required
def admin_ressources(request):
    ressources = Ressource.objects.all()
    return render(request, 'admin_reservation/ressources.html', {'ressources': ressources})

# Ajouter une ressource
@admin_required
def ajouter_ressource(request):
    if request.method == "POST":
        nom = request.POST.get("nom")
        type_res = request.POST.get("type")
        montant = request.POST.get("montant")

        if not (nom and type_res and montant):
            messages.error(request, "Tous les champs sont obligatoires.")
            return redirect('admin_reservation:ajouter_ressource')

        # Créer la ressource dans Oracle
        ressource = Ressource.objects.create(
            nom_ressource=nom,
            type_ressource=type_res,
            montant=float(montant),
            etat='DISPONIBLE',
            disponible=1
        )

        messages.success(request, "Ressource ajoutée avec succès dans Oracle !")
        return redirect('admin_reservation:admin_ressources')

    return render(request, "admin_reservation/ajouter_ressource.html")

# Modifier une ressource
@admin_required
def modifier_ressource(request, id_ressource):
    ressource = get_object_or_404(Ressource, id_ressource=id_ressource)
    if request.method == 'POST':
        ressource.nom_ressource = request.POST.get('nom')
        ressource.type_ressource = request.POST.get('type')
        ressource.montant = request.POST.get('montant')
        ressource.disponible = 1 if request.POST.get('disponible') == 'on' else 0
        ressource.save()
        messages.success(request, f"Ressource '{ressource.nom_ressource}' modifiée avec succès.")
        return redirect('admin_reservation:admin_ressources')
    
    return render(request, 'admin_reservation/modifier_ressource.html', {'ressource': ressource})

# Supprimer une ressource
@admin_required
def supprimer_ressource(request, id_ressource):
    ressource = get_object_or_404(Ressource, id_ressource=id_ressource)
    ressource.delete()
    messages.success(request, f"Ressource '{ressource.nom_ressource}' supprimée avec succès.")
    return redirect('admin_reservation:admin_ressources')


# Register admin si pas encore créé
def admin_register(request):
    if request.user.is_authenticated:
        return redirect('admin_reservation:admin_dashboard')

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        password2 = request.POST.get('password2')

        if not username or not password or not password2:
            messages.error(request, "Tous les champs sont obligatoires.")
        elif password != password2:
            messages.error(request, "Les mots de passe ne correspondent pas.")
        elif User.objects.filter(username=username).exists():
            messages.error(request, "Ce nom d’utilisateur existe déjà.")
        else:
            user = User.objects.create_user(username=username, password=password)
            user.is_superuser = True
            user.is_staff = True
            user.save()
            messages.success(request, "Admin enregistré avec succès. Connectez-vous maintenant.")
            return redirect('admin_reservation:admin_login')

    return render(request, 'admin_reservation/register.html')

@login_required
def admin_logout(request):
    logout(request)
    messages.success(request, "Vous êtes bien déconnecté.")
    return redirect('admin_reservation:admin_login')    
