from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('toggle/<int:task_id>/', views.toggle_task, name='toggle'),
    path('delete/<int:task_id>/', views.delete_task, name='delete'),
] # this tells when some when visits app's root -> run home
# But Django still doesn’t know this app exists in routing. We need to connect it to the project.