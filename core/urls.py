from django.urls import path
from .views import *

urlpatterns = [
	path('test/', test_api),
	path('vehicles/', get_vehicles),
	path('bookings/', bookings),
	path('bookings/<int:booking_id>/complete/', complete_booking),
]