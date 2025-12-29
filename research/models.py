from django.db import models

class Topic(models.Model):
    title = models.CharField(max_length=200)
    main_image = models.ImageField(upload_to='topics/')  
    
    # Detail Page Content
    image_one = models.ImageField(upload_to='topics/')
    desc_one = models.TextField()
    
    image_two = models.ImageField(upload_to='topics/')
    desc_two = models.TextField()

    def __str__(self):
        return self.title