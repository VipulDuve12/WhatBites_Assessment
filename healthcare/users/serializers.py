from rest_framework import serializers
from django.contrib.auth import get_member_model
from django.contrib.auth.password_validation import validate_password

Member = get_member_model()

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, validators=[validate_password])

    class Meta:
        model = Member
        fields = ("id", "membername", "email", "password")

    def create(self, validated_data):
        member = Member.objects.create_member(
            email=validated_data['email'],
            membername=validated_data['membername'],
            password=validated_data['password']
        )
        return member
