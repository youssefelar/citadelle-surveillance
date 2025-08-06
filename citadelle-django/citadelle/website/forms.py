from django import forms
from django.core.mail import send_mail
from django.conf import settings
from .models import Contact


class ContactForm(forms.ModelForm):
    """Contact form for website visitors"""
    
    class Meta:
        model = Contact
        fields = ['name', 'email', 'phone', 'company', 'subject', 'message', 'consent']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Votre nom complet',
                'required': True
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'votre.email@exemple.com',
                'required': True
            }),
            'phone': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': '01 23 45 67 89'
            }),
            'company': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Nom de votre entreprise'
            }),
            'subject': forms.Select(attrs={
                'class': 'form-control'
            }),
            'message': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Décrivez votre demande en détail...',
                'rows': 5,
                'required': True
            }),
            'consent': forms.CheckboxInput(attrs={
                'class': 'form-check-input',
                'required': True
            })
        }
        labels = {
            'name': 'Nom complet *',
            'email': 'Adresse email *',
            'phone': 'Téléphone',
            'company': 'Entreprise',
            'subject': 'Sujet de votre demande',
            'message': 'Votre message *',
            'consent': 'J\'accepte le traitement de mes données personnelles *'
        }
        help_texts = {
            'consent': 'En cochant cette case, vous acceptez que vos données personnelles soient traitées pour répondre à votre demande, conformément à notre politique de confidentialité.'
        }
    
    def clean_consent(self):
        consent = self.cleaned_data.get('consent')
        if not consent:
            raise forms.ValidationError(
                'Vous devez accepter le traitement de vos données personnelles pour continuer.'
            )
        return consent
    
    def clean_email(self):
        email = self.cleaned_data.get('email')
        if email:
            email = email.lower().strip()
        return email
    
    def clean_phone(self):
        phone = self.cleaned_data.get('phone')
        if phone:
            # Remove common phone formatting
            phone = ''.join(filter(str.isdigit, phone))
            if len(phone) < 10:
                raise forms.ValidationError(
                    'Veuillez saisir un numéro de téléphone valide (au moins 10 chiffres).'
                )
        return phone
    
    def send_notification_email(self):
        """Send notification email to site administrators"""
        if hasattr(settings, 'CONTACT_EMAIL') and settings.CONTACT_EMAIL:
            subject = f"Nouveau message de contact - {self.cleaned_data['subject']}"
            message = f"""
Nouveau message de contact reçu sur le site {getattr(settings, 'SITE_NAME', 'Citadelle Surveillance')}

Nom: {self.cleaned_data['name']}
Email: {self.cleaned_data['email']}
Téléphone: {self.cleaned_data.get('phone', 'Non renseigné')}
Entreprise: {self.cleaned_data.get('company', 'Non renseignée')}
Sujet: {self.get_subject_display()}

Message:
{self.cleaned_data['message']}

---
Message envoyé automatiquement depuis le formulaire de contact.
            """
            
            try:
                send_mail(
                    subject=subject,
                    message=message,
                    from_email=settings.DEFAULT_FROM_EMAIL,
                    recipient_list=[settings.CONTACT_EMAIL],
                    fail_silently=False,
                )
            except Exception as e:
                # Log the error but don't fail the form submission
                print(f"Erreur lors de l'envoi de l'email de notification: {e}")


class SearchForm(forms.Form):
    """Search form for the website"""
    q = forms.CharField(
        max_length=200,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Rechercher sur le site...',
            'aria-label': 'Recherche'
        }),
        label='Recherche'
    )
    
    def clean_q(self):
        query = self.cleaned_data.get('q')
        if query:
            query = query.strip()
            if len(query) < 2:
                raise forms.ValidationError(
                    'La recherche doit contenir au moins 2 caractères.'
                )
        return query