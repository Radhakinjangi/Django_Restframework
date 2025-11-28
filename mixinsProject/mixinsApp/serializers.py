from rest_framework import serializers
from .models import Student

class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = '__all__'        #to include all fields of the Student model
        #fields = ['id', 'name','score']  #to include specific fields of the Student model