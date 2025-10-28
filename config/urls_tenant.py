from django.urls import path, include

urlpatterns = [
    path('projects/', include('projects.urls')),
    path('tasks/', include('tasks.urls')),
]
