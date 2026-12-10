from django.urls import path
from .views import Home, ListSpecialties, DetailsSpecialty, ListSpecialtyView, AddSpecialtyView

urlpatterns = [
    path('home/<str:name>/', Home, name='home'),
    path('specialties/', ListSpecialtyView.as_view(), name='listSpecialties'),
    path('specialties/create/', AddSpecialtyView.as_view(), name='createSpecialty'),
    path('specialties/<int:id>/', DetailsSpecialty, name='detailsSpecialty'),
]