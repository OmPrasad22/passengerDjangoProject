from django.shortcuts import render
from passengerApp.models import Passenger
from django.db.models import Max

# Create your views here.
def showPassenger(request):
    passengers = Passenger.objects.all()
    passengersDict = {'passengers': passengers}
    return render(request, 'passengerApp/passenger.html', passengersDict)

def showOnlyFirstAndLastName(request):
    passengers = Passenger.objects.values('firstName', 'lastName')
    passengersDict = {'passengers' : passengers}
    return render(request, 'passengerApp/passenger.html', passengersDict)

def showByFirstName(request, fn):
    passengers = Passenger.objects.filter(firstName__startswith=fn)
    passengersDict = {'passengers' : passengers}
    return render(request, 'passengerApp/passenger.html', passengersDict)
    
def showByLastName(request, ln):
    passengers = Passenger.objects.filter(lastName__startswith=ln)
    passengersDict = {'passengers' : passengers}
    return render(request, 'passengerApp/passenger.html', passengersDict)

def orderByRewardPoints(request):
    passengers = Passenger.objects.all().order_by('rewardPoints')
    passengersDict = {'passengers' : passengers}
    return render(request, 'passengerApp/passenger.html', passengersDict)

def maxRewardPoint(request):
    passengers = Passenger.objects.all().order_by('-rewardPoints')[0]
    passengersDict = {'passengers' : [passengers] if passengers else []}
    return render(request, 'passengerApp/passenger.html', passengersDict)
    