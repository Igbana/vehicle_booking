from django.contrib.auth.models import AbstractUser
from django.db import models

# User model ... use AbstractUser instead of reinventing the wheel
# Don't forget to add AUTH_USER_MODEL = 'core.User' in settings



class User(AbstractUser):
	phone = models.CharField(max_length=10, blank=True)

class Driver(models.Model):
	# OneToOneField is literally a ForeignKey, just plays unique
	user = models.OneToOneField(User, on_delete=models.CASCADE)
	license_number = models.CharField(max_length=50)
	is_available = models.BooleanField(default=True)

	def __str__(self):
		return self.user.username
	
class Vehicle(models.Model):
	driver = models.OneToOneField(Driver, on_delete=models.CASCADE)
	plate_number = models.CharField(max_length=10)
	vehicle_type = models.CharField(max_length=50)
	is_available = models.BooleanField(default=True)

	def __str__(self):
		return self.plate_number

class Booking(models.Model):
	STATUS_CHOICES = [
		('PENDING', 'Pending'),
		('ACCEPTED', 'Accepted'),
		('IN_PROGRESS', 'In Progress'),
		('COMPLETED', 'Completed'),
		('CANCELLED', 'Cancelled'),
	]
	user = models.ForeignKey(User, on_delete=models.CASCADE)
	vehicle = models.ForeignKey(Vehicle, on_delete=models.SET_NULL, null=True, blank=True)
	
	pickup_location = models.CharField(max_length=255)
	dropoff_location = models.CharField(max_length=255)

	status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='PENDING')
	created_at = models.DateTimeField(auto_now_add=True)

	def __str__(self):
		return f"{self.user.username} - {self.status}"