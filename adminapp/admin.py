from django.contrib import admin
from .models import Election, Candidate, Result

admin.site.register(Election)
admin.site.register(Candidate)
admin.site.register(Result)
