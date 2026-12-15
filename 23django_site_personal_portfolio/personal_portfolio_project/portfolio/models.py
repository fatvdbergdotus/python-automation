from django.db import models

# python -m pip install Pillow

# Create your models here.
# docs.django project documentation: https://docs.djangoproject.com/en/5.2/topics/db/models/fields/#field-types

class Project(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    image = models.ImageField(upload_to='portfolio/images/')
    url = models.URLField(max_length=200, blank=True)

    def __str__(self): # return a human-readable string representation of the model (for instance, in the admin interface)
        return self.title

