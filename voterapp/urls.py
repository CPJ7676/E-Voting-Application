from django.urls import path
from . import views

urlpatterns = [
    path("register/", views.voter_register, name="voter_register"),  
    path("dashboard/", views.voter_dashboard, name="voter_dashboard"),  
    path("election/<int:election_id>/vote/", views.vote, name="vote"), 
    path("election/<int:election_id>/results/", views.election_results, name="election_results"),  
]
