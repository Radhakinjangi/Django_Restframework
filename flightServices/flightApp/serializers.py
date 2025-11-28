from rest_framework import serializers
from.models import Flight,Passenger,Reservation

class FlightSerializer(serializers.ModelSerializer):

    #Add SINGLE FIELD Validations (validate_<field>)
    def validate_flightNumber(self, value):
        import re
        pattern = r'^[A-Z]{2}\d{3}$'
        if not re.match(pattern, value):
            raise serializers.ValidationError(
                "Flight number must be 2 letters followed by 3 digits (e.g., AI203)."
            )
        return value

    def validate_departureCity(self, value):
        if value and any(char.isdigit() for char in value):
            raise serializers.ValidationError("City name cannot contain numbers.")
        return value

    def validate_dateOfDeparture(self, value):
        from datetime import date
        if value < date.today():
            raise serializers.ValidationError("Date of departure cannot be in the past.")
        return value
    
    #MULTIPLE FIELD Validation (validate())
    
    def validate(self, data):

        # City check
        if data['departureCity'] == data['arrivalCity']:
            raise serializers.ValidationError(
                "Departure and arrival cities must be different."
            )

        # Time check (only valid for same day flights)
        if data['arrivalTime'] <= data['departureTime']:
            raise serializers.ValidationError(
                "Arrival time must be later than departure time."
            )

        return data

    class Meta:
        model = Flight
        fields = '__all__'  

class PassengerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Passenger
        fields = '__all__'

class ReservationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Reservation
        fields = '__all__'