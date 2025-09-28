from django.db import models

class JobDescription(models.Model):
    title = models.CharField(max_length=255)
    text = models.TextField()
    vector = models.JSONField(null=True, blank=True) # Storing the vector as a JSON list
    upload_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

class CV(models.Model):
    candidate_name = models.CharField(max_length=255)
    text = models.TextField()
    vector = models.JSONField(null=True, blank=True) # Storing the vector as a JSON list
    upload_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.candidate_name
