from django.db import models

# Create your models here.
class Flight(models.Model):
    flightNumber = models.CharField(max_length=10)
    operatingAirlines = models.CharField(max_length=100)
    departureCity = models.CharField(max_length=100,blank=True,null=True)
    arrivalCity = models.CharField(max_length=100)
    dateOfDeparture = models.DateField()
    departureTime = models.TimeField()
    arrivalTime = models.TimeField()

class Passenger(models.Model):
    firstName = models.CharField(max_length=100)
    lastName = models.CharField(max_length=100)
    email = models.EmailField()
    phoneNumber = models.CharField(max_length=15)

class Reservation(models.Model):
    flight = models.ForeignKey(Flight, on_delete=models.CASCADE)
    passenger = models.OneToOneField(Passenger, on_delete=models.CASCADE)
    checkedIn = models.BooleanField(default=False)
    numberOfBags = models.IntegerField(default=0)