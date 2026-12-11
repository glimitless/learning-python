from django.shortcuts import render

def employee_detail(request, id):
    return render(request, 'employee_detail.html')