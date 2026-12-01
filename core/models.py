from django.db import models

# Create your models here.

class Tag(models.Model):
    name = models.CharField(max_length=300,unique=True)

    def __str__(self):
        return self.name


class Project(models.Model):
    title = models.CharField(max_length=300)
    tag = models.ManyToManyField(Tag,related_name='tags',blank=True)
    github_link = models.CharField(blank=True)
    tagline = models.CharField(max_length=300)
    category = models.CharField()
    demo_link = models.CharField(blank=True)
    


    def __str__(self):
        return self.title
