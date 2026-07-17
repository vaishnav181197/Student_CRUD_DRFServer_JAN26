from django.shortcuts import render
from rest_framework.viewsets import ModelViewSet
from api.serializers import StudentSerializer
from api.models import Student
# Create your views here.


class StudentViewSet(ModelViewSet):
    serializer_class=StudentSerializer
    queryset=Student.objects.all()
