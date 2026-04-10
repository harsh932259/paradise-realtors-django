from django.db import models

class Property(models.Model):
    title = models.CharField(max_length=200)
    location = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=12, decimal_places=2)
    bedrooms = models.IntegerField(default=0)
    bathrooms = models.IntegerField(default=0)
    description = models.TextField()
    
    # Categories
    is_for_sale = models.BooleanField(default=False)
    is_for_rent = models.BooleanField(default=False)
    is_plot = models.BooleanField(default=False) 
    
    # 5 Image Upload Slots
    image = models.ImageField(upload_to='property_images/', null=True, blank=True)
    image2 = models.ImageField(upload_to='property_images/', null=True, blank=True)
    image3 = models.ImageField(upload_to='property_images/', null=True, blank=True)
    image4 = models.ImageField(upload_to='property_images/', null=True, blank=True)
    image5 = models.ImageField(upload_to='property_images/', null=True, blank=True)

    def __str__(self):
        return self.title