from django.urls import path
from tenants import views

urlpatterns = [
    path('signup/', views.signup_tenant, name='tenant_signup'),
]
