from django.db import models

class Election(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField()
    total_votes = models.IntegerField(default=0)  

    def __str__(self):
        return self.title

class Candidate(models.Model):
    election = models.ForeignKey(Election, on_delete=models.CASCADE, related_name="candidates")
    name = models.CharField(max_length=255)
    party = models.CharField(max_length=255)
    total_votes = models.IntegerField(default=0)  

    def __str__(self):
        return f"{self.name} ({self.party}) - {self.election.title}"
    
class Result(models.Model):
    election = models.OneToOneField(Election, on_delete=models.CASCADE, related_name="result")
    winner = models.ForeignKey(Candidate, on_delete=models.SET_NULL, null=True, blank=True, related_name="won_elections")
    total_votes = models.PositiveIntegerField(default=0)
    status = models.CharField(max_length=20, default="Pending") 

    def __str__(self):
        return f"Result for {self.election.title}"