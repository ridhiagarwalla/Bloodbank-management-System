from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings
from django.utils import timezone
from django.db.models import Q
from .models import BloodRequest, DonorRequest
from .forms import BloodRequestForm
from dreg.models import DonorList


def blood_request_form(request):
    """Display and handle blood request form"""
    if request.method == 'POST':
        form = BloodRequestForm(request.POST)
        if form.is_valid():
            blood_request = form.save()
            messages.success(request, f'Blood request submitted successfully! Request ID: {blood_request.id}')
            return redirect(f'/blood-request/request/{blood_request.id}/')
    else:
        form = BloodRequestForm()
    
    return render(request, 'bloodrequest/request_form.html', {'form': form})


def donor_recommendations(request, request_id):
    """Display recommended donors for a blood request"""
    blood_request = get_object_or_404(BloodRequest, id=request_id)
    
    # Get compatible blood groups
    compatible_groups = get_compatible_blood_groups(blood_request.blood_group)
    
    # Find eligible donors
    donors = DonorList.objects.filter(
        blood_group__in=compatible_groups,
        is_available=True
    ).filter(
        Q(any_diseases='no') &
        Q(allergies='no') &
        Q(cardiac='no') &
        Q(bleeding_disorders='no') &
        Q(hbsAg_hcv_hIV='no')
    ).order_by('name')
    
    # Check which donors have already been contacted
    contacted_donor_ids = DonorRequest.objects.filter(
        blood_request=blood_request
    ).values_list('donor_id', flat=True)
    
    # Separate contacted and available donors
    available_donors = donors.exclude(id__in=contacted_donor_ids)
    contacted_donors = donors.filter(id__in=contacted_donor_ids)
    
    context = {
        'blood_request': blood_request,
        'available_donors': available_donors,
        'contacted_donors': contacted_donors,
        'compatible_groups': compatible_groups,
    }
    
    return render(request, 'bloodrequest/donor_recommendations.html', context)


def send_donor_request(request, request_id, donor_id):
    """Send notification to a specific donor"""
    blood_request = get_object_or_404(BloodRequest, id=request_id)
    donor = get_object_or_404(DonorList, id=donor_id)
    
    # Check if already contacted
    donor_request, created = DonorRequest.objects.get_or_create(
        blood_request=blood_request,
        donor=donor,
        defaults={'status': 'contacted', 'contact_date': timezone.now()}
    )
    
    if not created and donor_request.status != 'not_contacted':
        messages.warning(request, f'{donor.name} has already been contacted for this request.')
        return redirect(f'/blood-request/request/{request_id}/')
    
    # Send email notification
    try:
        subject = f'Blood Donation Request - {blood_request.get_blood_group_display()}'
        message = f"""
Dear {donor.name},

We have an urgent blood donation request that matches your blood group ({donor.get_blood_group_display()}).

Request Details:
- Requester: {blood_request.requester_name}
- Blood Group Needed: {blood_request.get_blood_group_display()}
- Quantity: {blood_request.quantity} units
- Required Date: {blood_request.required_date}
- Urgency: {blood_request.get_urgency_display()}
- Hospital: {blood_request.hospital_name or 'Not specified'}

{f'Additional Notes: {blood_request.notes}' if blood_request.notes else ''}

If you are available and willing to donate, please contact us immediately.

Thank you for your generosity!

Blood Bank Management System
        """
        
        send_mail(
            subject,
            message,
            settings.DEFAULT_FROM_EMAIL,
            [donor.email],
            fail_silently=False,
        )
        
        # Update donor request status
        donor_request.status = 'contacted'
        donor_request.contact_date = timezone.now()
        donor_request.save()
        
        # Update donor's last contact date
        donor.last_contact_date = timezone.now()
        donor.save()
        
        messages.success(request, f'Request notification sent to {donor.name} successfully!')
        
    except Exception as e:
        messages.error(request, f'Failed to send notification to {donor.name}. Error: {str(e)}')
    
    return redirect(f'/blood-request/request/{request_id}/')


def request_status(request, request_id):
    """Display the status of a blood request"""
    blood_request = get_object_or_404(BloodRequest, id=request_id)
    donor_requests = DonorRequest.objects.filter(blood_request=blood_request).order_by('-contact_date')
    
    context = {
        'blood_request': blood_request,
        'donor_requests': donor_requests,
    }
    
    return render(request, 'bloodrequest/request_status.html', context)


def get_compatible_blood_groups(requested_group):
    """Get list of compatible blood groups for donation"""
    compatibility_map = {
        'a+': ['a+', 'a-', 'o+', 'o-'],
        'a-': ['a-', 'o-'],
        'b+': ['b+', 'b-', 'o+', 'o-'],
        'b-': ['b-', 'o-'],
        'ab+': ['a+', 'a-', 'b+', 'b-', 'ab+', 'ab-', 'o+', 'o-'],
        'ab-': ['a-', 'b-', 'ab-', 'o-'],
        'o+': ['o+', 'o-'],
        'o-': ['o-'],
    }
    return compatibility_map.get(requested_group, [requested_group])


def blood_request_list(request):
    """Display list of all blood requests"""
    requests = BloodRequest.objects.all().order_by('-date_requested')
    context = {
        'requests': requests,
    }
    return render(request, 'bloodrequest/request_list.html', context)