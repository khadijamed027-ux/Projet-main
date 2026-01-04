from django.urls import path
from . import views

app_name = 'gestion_reservation'

urlpatterns = [
    path('', views.index, name='index'),
    path('mes-reservations/', views.mes_reservations, name='mes_reservations'),
    path('nouvelle-reservation/', views.creer_reservation, name='creer_reservation'),
    path('annuler/<int:reservation_id>/', views.annuler_reservation, name='annuler_reservation'),
    path('ressources/', views.consulter_ressources, name='consulter_ressources'),
    
    
    # <-- Ajout de cette ligne -->
    path('reserver/<int:ressource_id>/', views.reserver, name='reserver'),

]