from django.urls import path
from . import views

urlpatterns = [
    path('', views.jobseekerhomepage, name='jobseekerhomepage'),
    path('addprofile/', views.addprofile, name='addprofile'),
    path('profilelist/', views.profilelist, name='profilelist'),
]