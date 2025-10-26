from django import forms
from .models import BloodRequest


class BloodRequestForm(forms.ModelForm):
    class Meta:
        model = BloodRequest
        fields = [
            'requester_name', 'requester_email', 'requester_phone',
            'hospital_name', 'blood_group', 'quantity', 'urgency',
            'required_date', 'notes'
        ]
        widgets = {
            'requester_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter your full name'
            }),
            'requester_email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter your email address'
            }),
            'requester_phone': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter your phone number'
            }),
            'hospital_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter hospital name (optional)'
            }),
            'blood_group': forms.Select(attrs={
                'class': 'form-control'
            }),
            'quantity': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': '1',
                'max': '10',
                'placeholder': 'Number of units needed'
            }),
            'urgency': forms.Select(attrs={
                'class': 'form-control'
            }),
            'required_date': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),
            'notes': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Any additional notes or requirements'
            })
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Set minimum date to today
        from datetime import date
        self.fields['required_date'].widget.attrs['min'] = date.today().strftime('%Y-%m-%d')
    
    def clean_quantity(self):
        quantity = self.cleaned_data.get('quantity')
        if quantity and quantity > 10:
            raise forms.ValidationError("Maximum 10 units can be requested at once.")
        return quantity
    
    def clean_required_date(self):
        required_date = self.cleaned_data.get('required_date')
        if required_date:
            from datetime import date
            if required_date < date.today():
                raise forms.ValidationError("Required date cannot be in the past.")
        return required_date
