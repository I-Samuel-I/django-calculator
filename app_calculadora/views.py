from django.shortcuts import render
from django.http import HttpResponse
from .models import OperationHistory


def home(request):

    result = None

    if not request.session.session_key:
        request.session.create()

    if request.method == "POST":
        a = float(request.POST.get('num1', 0))
        b = float(request.POST.get('num2', 0))
        operation = request.POST.get('operation')

        symbol = ""

        if operation == 'add':
            result = add(a, b)
            symbol = '+'

        elif operation == 'subtract':
            result = subtract(a, b)
            symbol = '-'

        elif operation == 'multiply':
            result = multiply(a, b)
            symbol = '*'

        elif operation == 'divide':
            result = divide(a, b)
            symbol = '/'
        
        if result is not None:
            OperationHistory.objects.create(
            session_id = request.session.session_key,
            num1 = a,
            num2 = b,
            operation = symbol,
            result = result
        )
        else:
            result = "Operação inválida, não é possível dividir por zero"      

    history = OperationHistory.objects.filter(
        session_id=request.session.session_key).order_by('-created_at')[:10]

    return render(request, 'home.html', {'result': result, 'history': history})


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b != 0:
        return a / b
    else:
        return None
