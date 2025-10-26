from django.test import TestCase, Client
from django.urls import reverse
from django.utils import timezone
from datetime import date, timedelta
from .models import BloodRequest, DonorRequest
from dreg.models import DonorList


class BloodRequestTestCase(TestCase):
    def setUp(self):
        """Set up test data"""
        # Create test donors
        self.donor_a_plus = DonorList.objects.create(
            name="Test Donor A+",
            gender="male",
            date_of_birth=date(1990, 1, 1),
            blood_group="a+",
            phone_number=1234567890,
            email="donor.aplus@test.com",
            occupation="Engineer",
            home_address="Test Address",
            last_donate_date="2024-01-01",
            any_diseases="no",
            allergies="no",
            cardiac="no",
            bleeding_disorders="no",
            hbsAg_hcv_hIV="no",
            is_available=True
        )
        
        self.donor_o_plus = DonorList.objects.create(
            name="Test Donor O+",
            gender="female",
            date_of_birth=date(1992, 1, 1),
            blood_group="o+",
            phone_number=1234567891,
            email="donor.oplus@test.com",
            occupation="Doctor",
            home_address="Test Address 2",
            last_donate_date="2024-01-01",
            any_diseases="no",
            allergies="no",
            cardiac="no",
            bleeding_disorders="no",
            hbsAg_hcv_hIV="no",
            is_available=True
        )
        
        # Create test blood request
        self.blood_request = BloodRequest.objects.create(
            requester_name="Test Requester",
            requester_email="requester@test.com",
            requester_phone="9876543210",
            blood_group="a+",
            quantity=2,
            urgency="high",
            required_date=date.today() + timedelta(days=1)
        )

    def test_blood_request_creation(self):
        """Test blood request creation"""
        self.assertEqual(self.blood_request.requester_name, "Test Requester")
        self.assertEqual(self.blood_request.blood_group, "a+")
        self.assertEqual(self.blood_request.status, "pending")

    def test_donor_eligibility(self):
        """Test donor eligibility checking"""
        self.assertTrue(self.donor_a_plus.is_eligible)
        self.assertTrue(self.donor_o_plus.is_eligible)

    def test_blood_group_compatibility(self):
        """Test blood group compatibility logic"""
        from .views import get_compatible_blood_groups
        
        # A+ should be compatible with A+, A-, O+, O-
        compatible_groups = get_compatible_blood_groups("a+")
        self.assertIn("a+", compatible_groups)
        self.assertIn("a-", compatible_groups)
        self.assertIn("o+", compatible_groups)
        self.assertIn("o-", compatible_groups)
        
        # O- should only be compatible with O-
        compatible_groups = get_compatible_blood_groups("o-")
        self.assertEqual(compatible_groups, ["o-"])

    def test_donor_request_creation(self):
        """Test donor request relationship creation"""
        donor_request = DonorRequest.objects.create(
            blood_request=self.blood_request,
            donor=self.donor_a_plus,
            status="contacted",
            contact_date=timezone.now()
        )
        
        self.assertEqual(donor_request.blood_request, self.blood_request)
        self.assertEqual(donor_request.donor, self.donor_a_plus)
        self.assertEqual(donor_request.status, "contacted")

    def test_blood_request_form_view(self):
        """Test blood request form view"""
        client = Client()
        response = client.get('/blood-request/new/')
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Blood Request Form")

    def test_donor_recommendations_view(self):
        """Test donor recommendations view"""
        client = Client()
        response = client.get(f'/blood-request/request/{self.blood_request.id}/')
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Blood Request Summary")

    def test_request_status_view(self):
        """Test request status view"""
        client = Client()
        response = client.get(f'/blood-request/request/{self.blood_request.id}/status/')
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Blood Request Status")

    def test_send_donor_request_view(self):
        """Test send donor request view"""
        client = Client()
        response = client.get(f'/blood-request/request/{self.blood_request.id}/contact/{self.donor_a_plus.id}/')
        # Should redirect after sending request
        self.assertEqual(response.status_code, 302)

    def test_request_list_view(self):
        """Test request list view"""
        client = Client()
        response = client.get('/blood-request/')
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Blood Requests")

    def test_donor_availability_filtering(self):
        """Test that only available donors are shown"""
        # Make one donor unavailable
        self.donor_a_plus.is_available = False
        self.donor_a_plus.save()
        
        # Check that only available donors are returned
        available_donors = DonorList.objects.filter(is_available=True)
        self.assertIn(self.donor_o_plus, available_donors)
        self.assertNotIn(self.donor_a_plus, available_donors)

    def test_health_condition_filtering(self):
        """Test that donors with health conditions are filtered out"""
        # Add a health condition to one donor
        self.donor_a_plus.any_diseases = "yes"
        self.donor_a_plus.save()
        
        # Check that only healthy donors are returned
        healthy_donors = DonorList.objects.filter(
            any_diseases="no",
            allergies="no",
            cardiac="no",
            bleeding_disorders="no",
            hbsAg_hcv_hIV="no"
        )
        self.assertIn(self.donor_o_plus, healthy_donors)
        self.assertNotIn(self.donor_a_plus, healthy_donors)