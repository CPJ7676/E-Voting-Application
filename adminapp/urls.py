from django.urls import path
from . import views

urlpatterns = [
    path("login/", views.user_login, name="user_login"),
    path("logout/", views.user_logout, name="user_logout"),

    path("deshboard/", views.admin_dashboard, name="admin_dashboard"),

    path("election/create/", views.create_election, name="create_election"),
    path("election/update/<int:election_id>/", views.update_election, name="update_election"),
    path("election/delete/<int:election_id>/", views.delete_election, name="delete_election"),
    
    path("candidate/create/", views.create_candidate, name="create_candidate"),
    path("candidate/update/<int:candidate_id>/", views.update_candidate, name="update_candidate"),
    path("candidate/delete/<int:candidate_id>/", views.delete_candidate, name="delete_candidate"),

    path("election/calculate/<int:election_id>/", views.calculate_results, name="calculate_results"),
    path("election/result/<int:election_id>/", views.view_result, name="view_result"),
]

