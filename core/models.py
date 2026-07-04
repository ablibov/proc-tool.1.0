from django.db import models

class Buyer_company(models.Model):
    company_name = models.CharField(max_length=200)
    company_email = models.EmailField()
    address = models.CharField(max_length=200)
    info = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.company_name
    
class Buyer_user(models.Model):
    company = models.ForeignKey(Buyer_company, on_delete=models.CASCADE, related_name='users')
    first_name = models.CharField(max_length=200)
    last_name = models.CharField(max_length=200)
    email = models.EmailField()
    phone_number = models.CharField(max_length=20)
    password = models.CharField(min_length=8, max_length=55)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.first_name
    

class Seller_company(models.Model):
    company_name = models.CharField(max_length=200)
    company_email = models.EmailField()
    address = models.CharField(max_length=200)
    info = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.company_name
    
class Seller_user(models.Model):
    company = models.ForeignKey(Seller_company, on_delete=models.CASCADE, related_name='users')
    first_name = models.CharField(max_length=200)
    last_name = models.CharField(max_length=200)
    email = models.EmailField()
    phone_number = models.CharField(max_length=20)
    password = models.CharField(min_length=8, max_length=55)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.first_name
    
class Inventory(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    

class Product(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    category = models.CharField(max_length=200)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

class Project(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    budget = models.DecimalField(max_digits=10, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title

class Request(models.Model):
    request_number = models.DecimalField
    comment = models.TextField()
    overall_price_change = models.DecimalField(max_digits=10, decimal_places=2)
    previous_request_number = models.DecimalField
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.request_number
    
class Request_product(models.Model):
    quantity = models.DecimalField(max_digits=10, decimal_places=2)
    offer_price = models.DecimalField(max_digits=10, decimal_places=2)
    request_number = models.DecimalField(max_digits=10, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.request_number
    
class Role(models.Model):
    title = models.CharField(max_length=200)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class Permission(models.Model):
    short_description = models.CharField(max_length=200)
    long_description = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name