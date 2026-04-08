import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'KLNaukri.settings')
django.setup()

# Override allowed hosts for testing
from django.conf import settings
settings.ALLOWED_HOSTS = ['*']

from django.test import Client
from adminapp.models import Useraccount

def run_tests():
    c = Client()
    
    print("Testing Signup...")
    signup_data = {
        'firstname': 'Test',
        'lastname': 'User',
        'email': 'testuser123@example.com',
        'phonenumber': '1234567890',
        'role': 'employer',
        'password': 'testpassword'
    }
    signup_response = c.post('/signup/', signup_data, HTTP_HOST='localhost')
    print("Signup Status Code:", signup_response.status_code)
    
    user = Useraccount.objects.filter(email='testuser123@example.com').first()
    if user:
        print("User created successfully!")
        print("Is password hashed?", user.password != 'testpassword')
    else:
        print("User creation failed!")

    print("\nTesting Login with Correct Credentials...")
    login_data = {
        'email': 'testuser123@example.com',
        'password': 'testpassword'
    }
    login_response = c.post('/login/', login_data, HTTP_HOST='localhost')
    print("Login Status Code (Correct Credentials):", login_response.status_code)
    print("Login Redirect URL:", login_response.url if hasattr(login_response, 'url') else 'No redirect')
    
    print("\nTesting Login with Incorrect Credentials...")
    login_data_wrong = {
        'email': 'testuser123@example.com',
        'password': 'wrongpassword'
    }
    login_response_wrong = c.post('/login/', login_data_wrong, HTTP_HOST='localhost')
    print("Login Status Code (Incorrect Credentials):", login_response_wrong.status_code)
    
    print("\nTesting Logout...")
    logout_response = c.post('/logout/', HTTP_HOST='localhost')
    print("Logout Status Code:", logout_response.status_code)

if __name__ == '__main__':
    # Cleanup previous run if exists
    Useraccount.objects.filter(email='testuser123@example.com').delete()
    run_tests()
