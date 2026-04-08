# 1. Understand the system
## Core actors:
- Customer (books ride)
- Driver
- Admin

## Core features:
- User authentication
- Vehicle listing
- Booking system
- Availability tracking
- Pricing
- Notifications (optional)
- Payment (optional for now)

# 2. Desgin the backend

## Main entities (tables)
- User
- Driver
- Vehicle
- Booking
- Payment (optional)
- Location (optional)
### Example relationships:
- A Driver has one Vehicle
- A User can have many Bookings
- A Vehicle can have many Bookings
- A Booking belongs to one User + one Vehicle

## Schema
User
- id
- name
- email
- phone

Driver
- id
- user (FK)
- license_number
- status

Vehicle
- id
- driver (FK)
- plate_number
- type
- is_available

Booking
- id
- user (FK)
- vehicle (FK)
- pickup_location
- dropoff_location
- status (pending, accepted, completed, cancelled)
- timestamp

# 3. Setup Django project
- `django-admin startproject vehicle_booking`
- `python manage.py startapp core`
- Add new app (and rest_framework) to installed apps
- `pip install djangorestframework`

# 4. Develop models
Your system needs to answer:
- Who is booking? → User
- Who is driving? → Driver
- What is being booked? → Vehicle
- What connects everything? → Booking
NB:
1-1: OneToOneField
1-M: ForeignKey
M-1: ManyToOneField


- `python manage.py makemigrations`
- `python manage.py migrate`

# 5. Register in admin
`admin.site.register(Class)`
Then create super user

# 6. Business logic
`transaction.atomic()` makes it 'success or nothing'
`select_for_update()` prevents two users from booking at the same time

# 7. JWT Auth

Add this to 
REST_FRAMEWORK = {
	'DEFAULT_AUTHENTICATION_CLASSES': (
		'rest_famework_simplejwt.authentication.JWTAuthentication'
	),
}

SIMPLE_JWT = {
	'ACCESS_TOKEN_LIFETIME': timedelta(minutes=60),
	'AUTH_HEADER_TYPES': ('Bearer',),
}

# 8. Permission and roles

# 9. Deploy to render
## Django Setup
- pip install gunicorn

- touch build.sh // in the root directory

- add this to the : 
#!/usr/bin/env bash
set -o errexit
pip install -r requirements.txt
python manage.py migrate
python manage.py collectstatic --noinput

- Make the bash executable
chmod +x build.sh

- Allow render host
ALLOWED_HOSTS = ['*']  # safe for now (we’ll tighten later)

- Add this to settings.py
STATIC_URL = '/static/'
STATIC_ROOT = os.path.join(BASE_DIR, 'staticfiles')

- Add whitenoise
pip install whitenoise

- Add the middleware for security and whitenoise
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'whitenoise.middleware.WhiteNoiseMiddleware',
    ...
]

- pip freeze > requirements.txt
## git setup
