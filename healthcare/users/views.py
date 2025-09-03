from rest_framework import generics
from .serializers import RegisterSerializer
from django.contrib.auth import get_member_model

Member = get_member_model()

class RegisterView(generics.CreateAPIView):
    queryset = Member.objects.all()
    serializer_class = RegisterSerializer
