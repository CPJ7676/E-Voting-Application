from django.db import models
from django.contrib.auth.models import User
from adminapp.models import Election, Candidate

class Voter(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    voter_id = models.CharField(max_length=20, unique=True, null=True, blank=True)
    has_voted = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.user.username} (Voter ID: {self.voter_id})"

class Vote(models.Model):
    election = models.ForeignKey(Election, on_delete=models.CASCADE)
    voter = models.ForeignKey(Voter, on_delete=models.CASCADE)
    candidate = models.ForeignKey(Candidate, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.voter.user.username} voted for {self.candidate.name} in {self.election.title}"
