from django.db import models



# Create your models here.


class me(models.Model):
    name = models.CharField(max_length=100)
    bio = models.TextField()
    about = models.TextField()
    profile_picture = models.ImageField(upload_to='media/')
    techinical_skills = models.TextField()

    def __str__(self):
        return self.name
    
class Contact(models.Model):
    email = models.EmailField(max_length=254)
    whastapp = models.CharField(max_length=15)
    linkedin = models.URLField(max_length=200)

    def __str__(self):
        return self.email
    
class projects(models.Model):
    title = models.CharField(max_length=200)
    short_description = models.TextField()
    image = models.ImageField(upload_to='media/')
    github_link = models.URLField(max_length=200)
    live_link = models.URLField(max_length=200, blank=True, null=True)

    def __str__(self):
        return self.title


class resume(models.Model):
    file = models.FileField(upload_to='media/')

    def __str__(self):
        return f"Resume {self.id}"
    
