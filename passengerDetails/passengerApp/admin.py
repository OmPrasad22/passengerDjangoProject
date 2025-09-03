from django.contrib import admin
from passengerApp.models import Passenger

class PassengerAdmin(admin.ModelAdmin):
    list_display = ['firstName', 'lastName', 'email', 'rewardPoints']
    
# Register your models here.
admin.site.register(Passenger, PassengerAdmin)