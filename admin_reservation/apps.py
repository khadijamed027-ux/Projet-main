from django.apps import AppConfig


class AdminReservationConfig(AppConfig):
    name = "admin_reservation"


class GestionReservationConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'gestion_reservation'

    def ready(self):
        import gestion_reservation.signals