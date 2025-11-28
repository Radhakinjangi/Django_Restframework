from django.shortcuts import render
from django.http import JsonResponse
from .models import Employee
# Create your views here.
def  employeeView(request):
    #static data using dictionary in views
    # emp={
    #     'name':'John Doe',
    #     'age':30,
    #     'department':'Sales'

    # }
    # return JsonResponse(emp)

    #dynamic data from database using model in views
    data = Employee.objects.all()
    response = {
        'employees': list(data.values())
    }
    return JsonResponse(response)