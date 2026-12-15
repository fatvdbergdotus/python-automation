from django.db import models

# Create your models here.
class Blog(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    image = models.ImageField(upload_to='blog_images/', blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self): # return a human-readable string representation of the model (for instance, in the admin interface)
            return self.title
    