from django.shortcuts import render
from .models import Flight,Passenger,Reservation
from .serializers import FlightSerializer,PassengerSerializer,ReservationSerializer 
from rest_framework import viewsets
from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework import status
from rest_framework import filters,permissions

@api_view(['POST'])
def findFlights(request):
    flights=Flight.objects.filter(departureCity=request.data['departureCity'],arrivalCity=request.data['arrivalCity'],dateOfDeparture=request.data['dateOfDeparture'])
    serializers=FlightSerializer(flights,many=True)
    return Response(serializers.data)

@api_view(['POST'])
def save_reservation(request):
    passenger=Passenger()
    passenger.firstName=request.data['firstName']
    passenger.lastName=request.data['lastName']
    passenger.email=request.data['email']
    passenger.phoneNumber=request.data['phoneNumber']
    passenger.save()

    flight=Flight.objects.get(id=request.data['flightId'])

    reservation=Reservation()
    reservation.flight=flight
    reservation.passenger=passenger
    reservation.checkedIn=False
    reservation.save()
    return Response("Reservation created successfully",status=status.HTTP_201_CREATED)

class FlightViewSet(viewsets.ModelViewSet):
    queryset = Flight.objects.all()
    serializer_class = FlightSerializer
    filter_backends = [filters.SearchFilter]
    search_fields = ['departureCity','arrivalCity','dateOfDeparture']
    permission_classes = [permissions.IsAuthenticated]

class PassengerViewSet(viewsets.ModelViewSet):
    queryset = Passenger.objects.all()
    serializer_class = PassengerSerializer

class ReservationViewSet(viewsets.ModelViewSet):
    queryset = Reservation.objects.all()
    serializer_class = ReservationSerializer

# Create your views here.
 