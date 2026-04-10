from django.shortcuts import render, get_object_or_404
from django.http import HttpRequest
from .models import Cars, Models

def index(request: HttpRequest):
    cars = Cars.objects.all()
    models = Models.objects.all()

    context = {
        'cars': cars,
        'models': models
    }

    return render(request, 'main/index.html', context)

def car_detail(request: HttpRequest, car_id: int):
    car = get_object_or_404(Cars, id=car_id)

    context = {
        'car': car
    }
    return render(request, 'main/car_detail.html', context)

def get_car_by_model(request: HttpRequest, model_id: int):
    model = get_object_or_404(Models, id=model_id)
    cars = Cars.objects.filter(car_model=model)

    context = {
        'model': model,
        'cars': cars
    }

    return render(request, 'main/get_car_company.html', context)
