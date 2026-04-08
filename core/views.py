from django.shortcuts import render
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from .models import Vehicle, Booking
from .serializers import VehicleSerializer, BookingSerializer
from rest_framework.permissions import IsAuthenticated

# Create your views here.
@api_view(['GET'])
def test_api(request):
	return Response({'message': 'API is working'})

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_vehicles(request):
	vehicles = Vehicle.objects.all()
	serializer = VehicleSerializer(vehicles, many=True, context={'request':request})
	return Response(serializer.data)

@api_view(['GET', 'POST'])
@permission_classes([IsAuthenticated])
def bookings(request):
	if request.method == 'GET':
		bookings = Booking.objects.all()
		serializer = BookingSerializer(bookings, many=True, context={'request':request})
		return Response(serializer.data)
	
	if request.method == 'POST':
		serializer = BookingSerializer(data = request.data, context={'request':request})
		if serializer.is_valid():
			serializer.save()
			return Response(serializer.data)
		else:
			return Response(serializer.errors)
		
@api_view(['POST'])
def complete_booking(request, booking_id):
	try:
		booking = Booking.objects.get(id=booking_id)
	except Booking.DoesNotExist:
		return Response({'error': 'Booking not found'}, status=404)
		
	booking.status = 'COMPLETED'
	booking.vehicle.is_available = True
	booking.vehicle.save()
	booking.save()

	return Response({'message': 'Booking completed'})