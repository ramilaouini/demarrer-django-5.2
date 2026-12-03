from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path

from AppointmentApp import views as appointment_views
from AccountApp import views as account_views

urlpatterns = [
    # Dashboard / Accueil
    path("", appointment_views.home, name="home"),

    # Rendez-vous
    path("appointments/", appointment_views.appointment_list, name="appointment_list"),
    path("appointments/new/", appointment_views.appointment_create, name="appointment_create"),

    # Médecins
    path("doctors/", account_views.doctor_list, name="doctor_list"),

    # Patients
    path("patients/", account_views.patient_list, name="patient_list"),
    path("patients/new/", account_views.patient_create, name="patient_create"),

    # Administration Django
    path("admin/", admin.site.urls),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
