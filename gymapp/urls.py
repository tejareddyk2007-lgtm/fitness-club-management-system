from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('members/', views.view_members, name='view_members'),
    path('add-member/', views.add_member, name='add_member'),
    path('edit-member/<int:id>/', views.edit_member, name='view_members'),
    path('delete-member/<int:id>/', views.delete_member, name='delete_member'),

]