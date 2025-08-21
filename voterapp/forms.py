from django import forms
from django.contrib.auth.models import User
from .models import Vote, Candidate

class VoterRegistrationForm(forms.ModelForm):
    voter_id = forms.CharField(
        min_length=6,
        max_length=20,
        required=True,
        help_text="Enter a unique Voter ID (6-20 characters)."
    )
    password = forms.CharField(widget=forms.PasswordInput)

    class Meta:
        model = User
        fields = ["username", "email", "password"]

class VoteForm(forms.ModelForm):
    class Meta:
        model = Vote
        fields = ["candidate"]
