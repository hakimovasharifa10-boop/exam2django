from django.urls import path
from . import views

urlpatterns = [
    path('', views.contact_list, name='contact_list'),
    path('create-contact/', views.create_contact, name='create_contact'),
    path('update-contact/<int:pk>/', views.update_contact, name='update_contact'),
    path('delete-contact/<int:pk>/', views.delete_contact, name='delete_contact'),
]