from django.shortcuts import render
from rest_framework.viewsets import ModelViewSet
from .models import Car
from .serializer import CarSerializer
from rest_framework.response import Response
from rest_framework.filters import OrderingFilter
# Create your views here.


class CarModelViewSet(ModelViewSet):
    queryset = Car.objects.all()
    serializer_class = CarSerializer
    filter_backends = [OrderingFilter]


    def get_queryset(self):
        cars = super().get_queryset()
        name = self.request.query_params.get("name")
        brand = self.request.query_params.get("brand")
        mileage_lte = self.request.query_params.get("mileage_lte")
        mileage_gte = self.request.query_params.get("mileage_gte")

        if name:
            cars = cars.filter(name__icontains = name)

        if brand:
            cars = cars.filter(brand__icontains = brand)
        
        if mileage_lte:
            cars = cars.filter(mileage__lte = mileage_lte)

        if mileage_gte:
            cars = cars.filter(mileage__gte = mileage_gte)

        return cars