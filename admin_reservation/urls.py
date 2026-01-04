from django.urls import path
from . import views

app_name = 'admin_reservation'

urlpatterns = [
    path('login/', views.admin_login, name='admin_login'),
    path('dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('reservations/', views.admin_reservations, name='admin_reservations'),
    path('reservations/valider/<int:reservation_id>/', views.valider_reservation, name='valider_reservation'),
    path('reservations/refuser/<int:reservation_id>/', views.refuser_reservation, name='refuser_reservation'),
    path('ressources/', views.admin_ressources, name='admin_ressources'),
    path('ressources/ajouter/', views.ajouter_ressource, name='ajouter_ressource'),
    path('ressources/modifier/<int:id_ressource>/', views.modifier_ressource, name='modifier_ressource'),
    path('ressources/supprimer/<int:id_ressource>/', views.supprimer_ressource, name='supprimer_ressource'),

    path('register/', views.admin_register, name='admin_register'),
    path('logout/', views.admin_logout, name='admin_logout'),
]