"""
URL configuration for passengerDetails project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.urls import path
from passengerApp import views

urlpatterns = [
    path('allPassenger/', views.showPassenger),
    path('f&lPassenger/', views.showOnlyFirstAndLastName),
    path('byFirstName/<str:fn>/', views.showByFirstName),
    path('byLastName/<str:ln>/', views.showByLastName),
    path('rewardPoints/', views.orderByRewardPoints),
    path('maxRewardPoint/', views.maxRewardPoint)
]
