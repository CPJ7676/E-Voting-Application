from django.contrib import messages
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.forms import AuthenticationForm
from adminapp.forms import CandidateForm, ElectionForm
from voterapp.models import Voter
from adminapp.models import Candidate, Election, Result

def user_login(request):
    
    if request.method == "POST":
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)

            if user.is_staff:  
                return redirect("admin_dashboard")  

            elif Voter.objects.filter(user=user).exists():
                return redirect("voter_dashboard")  

            else:
                messages.error(request, "Invalid user role. Contact support.")
                return redirect("user_login")  

    else:
        form = AuthenticationForm()

    return render(request, "adminapp/login.html", {"form": form})

def user_logout(request):
    logout(request)
    return redirect("user_login")  

def admin_dashboard(request):
    elections = Election.objects.all()
    candidates = Candidate.objects.all()
    results = Result.objects.all()

    context = {
        "elections": elections,
        "candidates": candidates,
        "results": results,
        "total_elections": elections.count(),
        "total_candidates": candidates.count(),
    }
    return render(request, "adminapp/admin_dashboard.html", context)

def create_election(request):
    if request.method == "POST":
        form = ElectionForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Election created successfully!")
            return redirect("admin_dashboard")
    else:
        form = ElectionForm()
    return render(request, "adminapp/create_election.html", {"form": form})

def update_election(request, election_id):
    election = get_object_or_404(Election, id=election_id)

    if request.method == "POST":
        form = ElectionForm(request.POST, instance=election)
        if form.is_valid():
            form.save()
            messages.success(request, "Election updated successfully!")
            return redirect("admin_dashboard")
    else:
        form = ElectionForm(instance=election)

    return render(request, "adminapp/update_election.html", {"form": form, "election": election})

def delete_election(request, election_id):
    election = get_object_or_404(Election, id=election_id)

    if request.method == "POST":
        election.delete()
        messages.success(request, "Election deleted successfully!")
        return redirect("admin_dashboard")

    return render(request, "adminapp/delete_election.html", {"election": election})

def create_candidate(request):
    if request.method == "POST":
        form = CandidateForm(request.POST)
        if form.is_valid():
            candidate = form.save(commit=False)
            candidate.election = form.cleaned_data['election']  
            candidate.save()
            messages.success(request, "Candidate added successfully!")
            return redirect('admin_dashboard')  
    else:
        form = CandidateForm()
    
    return render(request, "adminapp/create_candidate.html", {"form": form})

def update_candidate(request, candidate_id):
    candidate = get_object_or_404(Candidate, id=candidate_id)

    if request.method == "POST":
        form = CandidateForm(request.POST, instance=candidate)
        if form.is_valid():
            form.save()
            messages.success(request, "Candidate updated successfully!")
            return redirect("admin_dashboard")
    else:
        form = CandidateForm(instance=candidate)

    return render(request, "adminapp/update_candidate.html", {"form": form, "candidate": candidate})

def delete_candidate(request, candidate_id):
    candidate = get_object_or_404(Candidate, id=candidate_id)

    if request.method == "POST":
        candidate.delete()
        messages.success(request, "Candidate deleted successfully!")
        return redirect("admin_dashboard")

    return render(request, "adminapp/delete_candidate.html", {"candidate": candidate})

def calculate_results(request, election_id):
    election = get_object_or_404(Election, id=election_id)
    candidates = Candidate.objects.filter(election=election)

    if not candidates.exists():
        messages.error(request, "No candidates found for this election.")
        return redirect("admin_dashboard")

    highest_votes = 0
    for candidate in candidates:
        if candidate.total_votes > highest_votes:
            highest_votes = candidate.total_votes

    top_candidates = []
    for candidate in candidates:
        if candidate.total_votes == highest_votes:
            top_candidates.append(candidate)

    if highest_votes == 0:
        messages.error(request, "No votes recorded.")
        return redirect("admin_dashboard")

    if len(top_candidates) > 1:
        result, created = Result.objects.update_or_create(
            election=election,
            defaults={"winner": None, "total_votes": election.total_votes, "status": "Draw"}
        )
        messages.warning(request, "Election result is a DRAW due to a tie.")
    else:
        winner = top_candidates[0]
        result, created = Result.objects.update_or_create(
            election=election,
            defaults={"winner": winner, "total_votes": election.total_votes, "status": "Winner Declared"}
        )
        messages.success(request, f"Results calculated! Winner: {winner.name} ({winner.party})")

    return redirect("admin_dashboard")

def view_result(request, election_id):
    election = get_object_or_404(Election, id=election_id)
    result = Result.objects.filter(election=election).first()

    if not result:
        messages.error(request, "Results have not been calculated yet.")
        return redirect("admin_dashboard")

    print(f"Election: {election.title}, Winner: {result.winner}, Status: {result.status}")  

    return render(request, "adminapp/result.html", {"result": result})
