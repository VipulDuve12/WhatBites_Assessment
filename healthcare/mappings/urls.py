from django.urls import path
from .views import AssociationListCreateView, AssociationDetailView, PatientAssociationsView

urlpatterns = [
    path("", AssociationListCreateView.as_view()),
    path("<int:pk>/", AssociationDetailView.as_view()),
    path("<int:patient_id>/", PatientAssociationsView.as_view()),
]
