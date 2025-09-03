from django.contrib.auth.models import AbstractMember
from django.db import models

class Member(AbstractMember):
    email = models.EmailField(unique=True)
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['membername']
