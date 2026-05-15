from django.db import models

class Payment(models.Model):
    customer_name = models.CharField(max_length=100)
    encrypted_card = models.BinaryField()

    def __str__(self):
        return self.customer_name