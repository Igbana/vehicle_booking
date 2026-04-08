from django.contrib import admin
from .models import User, Driver, Vehicle, Booking

# Register your models here.
admin.site.register(User)
admin.site.register(Driver)
admin.site.register(Vehicle)
admin.site.register(Booking)
