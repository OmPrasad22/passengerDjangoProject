from django.shortcuts import render
from passengerApp.models import Passenger

# Create your views here.
def showPassenger(request):
    passengers = Passenger.objects.all()
    passengersDict = {'passengers': passengers}
    return render(request, 'passengerApp/passenger.html', passengersDict)