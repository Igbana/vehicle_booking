from rest_framework import serializers
from .models import Vehicle, Booking
from django.db import transaction

class VehicleSerializer(serializers.ModelSerializer):
	class Meta:
		model=Vehicle
		fields = '__all__'

class BookingSerializer(serializers.ModelSerializer):
	class Meta:
		model=Booking
		fields = '__all__'
		read_only_fields = ['vehicle', 'status']

	def create(self, validated_data):
		request = self.context['request']
		with transaction.atomic():
			vehicle = Vehicle.objects.select_for_update().filter(is_available=True).first()

			if not vehicle:
				raise serializers.ValidationError("No vehicles available")
			vehicle.is_available = False
			vehicle.save()
			booking = Booking.objects.create(
				user=request.user,
				vehicle=vehicle,
				status='ACCEPTED',
				**validated_data
			)
			return booking
		