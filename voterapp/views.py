from django.contrib import messages
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.models import User  
from adminapp.models import Result
from .models import Election, Candidate, Voter, Vote
from .forms import VoteForm, VoterRegistrationForm

def voter_register(request):
    if request.method == "POST":
        form = VoterRegistrationForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data["username"]
            email = form.cleaned_data["email"]
            password = form.cleaned_data["password"]
            voter_id = form.cleaned_data["voter_id"]

            if Voter.objects.filter(voter_id=voter_id).exists():
                messages.error(request, "Voter ID already exists! Please use a unique Voter ID.")
                return redirect("voter_register")

            user = User.objects.create_user(username=username, email=email, password=password)  
            Voter.objects.create(user=user, voter_id=voter_id)

            login(request, user)
            return redirect("voter_dashboard")
    else:
        form = VoterRegistrationForm()

    return render(request, "voterapp/register.html", {"form": form})

def voter_dashboard(request):
    
    voter = get_object_or_404(Voter, user=request.user)
    elections = Election.objects.all()

    results = {}
    for result in Result.objects.all():
        results[result.election.id] = result

    return render(request, "voterapp/voter_dashboard.html", {
        "voter": voter,
        "elections": elections,
        "results": results,  
    })

def vote(request, election_id):
    
    election = get_object_or_404(Election, id=election_id)
    voter = get_object_or_404(Voter, user=request.user)
    
    if Result.objects.filter(election=election).exists():
        messages.error(request, "Voting is closed as results have already been calculated.")
        return redirect("voter_dashboard")

    existing_vote = Vote.objects.filter(voter=voter, election=election).first()

    if existing_vote:
        return render(request, "voterapp/vote.html", {
            "election": election,
            "voted": True,
            "selected_candidate": existing_vote.candidate,
        })

    if request.method == "POST":
        form = VoteForm(request.POST)
        if form.is_valid():
            selected_candidate = form.cleaned_data["candidate"]

            if selected_candidate.election != election:
                form.add_error("candidate", "Invalid candidate selection.")
            else:
                vote = form.save(commit=False)
                vote.election = election
                vote.voter = voter
                vote.save()

                selected_candidate.total_votes += 1
                selected_candidate.save()

                election.total_votes += 1
                election.save()

                voter.has_voted = True
                voter.save()

                return redirect("vote", election_id=election.id)  

    else:
        form = VoteForm()

    candidates = Candidate.objects.filter(election=election)

    return render(request, "voterapp/vote.html", {
        "election": election,
        "form": form,
        "candidates": candidates,
        "voted": False,  
    })

def election_results(request, election_id):
    
    election = get_object_or_404(Election, id=election_id)
    
    result = Result.objects.filter(election=election).first()

    if not result:
        messages.error(request, "Results are not available yet.")
        return redirect("voter_dashboard")

    candidates = Candidate.objects.filter(election=election).order_by("-total_votes")

    return render(request, "voterapp/election_results.html", {
        "election": election,
        "candidates": candidates,
        "winner": result.winner,  
        "status": result.status,  
    })