from rest_framework import generics, permissions
from .models import PatientDoctorAssociation
from .serializers import AssociationSerializer

class AssociationListCreateView(generics.ListCreateAPIView):
    queryset = PatientDoctorAssociation.objects.all()
    serializer_class = AssociationSerializer
    permission_classes = [permissions.IsAuthenticated]

class AssociationDetailView(generics.RetrieveDestroyAPIView):
    queryset = PatientDoctorAssociation.objects.all()
    serializer_class = AssociationSerializer
    permission_classes = [permissions.IsAuthenticated]

class PatientAssociationsView(generics.ListAPIView):
    serializer_class = AssociationSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return PatientDoctorAssociation.objects.filter(patient_id=self.kwargs['patient_id'])
