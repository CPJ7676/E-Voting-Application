from django import forms
from .models import Election, Candidate, Result

class ElectionForm(forms.ModelForm):
    class Meta:
        model = Election
        fields = ["title", "description"]

class CandidateForm(forms.ModelForm):
    class Meta:
        model = Candidate
        fields = ["election", "name", "party"]

class ResultForm(forms.ModelForm):
    class Meta:
        model = Result
        fields = ["election", "winner", "total_votes"]