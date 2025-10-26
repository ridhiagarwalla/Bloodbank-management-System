from django.db import models
from django.utils import timezone
from dreg.models import DonorList


class BloodRequest(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('sent', 'Request Sent'),
        ('accepted', 'Accepted'),
        ('rejected', 'Rejected'),
        ('completed', 'Completed'),
    ]
    
    BLOOD_GROUP_CHOICES = [
        ("a+", "A+"),
        ("a-", "A-"),
        ("b+", "B+"),
        ("b-", "B-"),
        ("o+", "O+"),
        ("o-", "O-"),
        ("ab+", "AB+"),
        ("ab-", "AB-"),
    ]
    
    requester_name = models.CharField(max_length=100)
    requester_email = models.EmailField(max_length=100)
    requester_phone = models.CharField(max_length=15)
    hospital_name = models.CharField(max_length=200, blank=True, null=True)
    blood_group = models.CharField(
        max_length=4,
        choices=BLOOD_GROUP_CHOICES
    )
    quantity = models.PositiveIntegerField(help_text="Quantity in units")
    urgency = models.CharField(
        max_length=20,
        choices=[
            ('low', 'Low'),
            ('medium', 'Medium'),
            ('high', 'High'),
            ('critical', 'Critical'),
        ],
        default='medium'
    )
    date_requested = models.DateTimeField(default=timezone.now)
    required_date = models.DateField(help_text="When blood is needed")
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='pending'
    )
    notes = models.TextField(blank=True, null=True, help_text="Additional notes or requirements")
    
    # Track which donors were contacted
    contacted_donors = models.ManyToManyField(
        DonorList,
        through='DonorRequest',
        blank=True,
        related_name='blood_requests'
    )
    
    def __str__(self):
        return f"{self.requester_name} - {self.get_blood_group_display()} - {self.quantity} units"
    
    class Meta:
        ordering = ['-date_requested']


class DonorRequest(models.Model):
    """Through model to track donor-request relationships and notification status"""
    STATUS_CHOICES = [
        ('not_contacted', 'Not Contacted'),
        ('contacted', 'Contacted'),
        ('responded', 'Responded'),
        ('accepted', 'Accepted'),
        ('declined', 'Declined'),
    ]
    
    blood_request = models.ForeignKey(BloodRequest, on_delete=models.CASCADE)
    donor = models.ForeignKey(DonorList, on_delete=models.CASCADE)
    contact_date = models.DateTimeField(null=True, blank=True)
    response_date = models.DateTimeField(null=True, blank=True)
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='not_contacted'
    )
    notes = models.TextField(blank=True, null=True)
    
    def __str__(self):
        return f"{self.donor.name} - {self.blood_request.requester_name}"
    
    class Meta:
        unique_together = ['blood_request', 'donor']