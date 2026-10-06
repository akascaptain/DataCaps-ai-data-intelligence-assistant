from django.db import models

# Create your models here.

class Dataset(models.Model):

    name = models.CharField(max_length=255)

    file = models.FileField(upload_to='datasets/')

    uploaded_at = models.DateTimeField(auto_now_add=True)

    status = models.CharField(
        max_length=50,
        default='Uploaded'
    )

    def __str__(self):
        return self.name