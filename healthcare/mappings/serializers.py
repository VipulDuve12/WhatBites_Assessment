from rest_framework import serializers
from .models import PatientDoctorAssociation

class AssociationSerializer(serializers.ModelSerializer):
    class Meta:
        model = PatientDoctorAssociation
        fields = "__all__"
