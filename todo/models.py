from django.db import models

class Task(models.Model):
    title = models.CharField("Titre", max_length=200)
    description = models.TextField("Description", blank=True)
    completed = models.BooleanField("Terminée ?", default=False)
    created_at = models.DateTimeField("Créée le", auto_now_add=True)

    def __str__(self):
        return self.title