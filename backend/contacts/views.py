import json
from django.shortcuts import get_object_or_404
from django.shortcuts import get_object_or_404
from inertia import render

from backend.contacts.models import Contact

class ContactView:
    def list_contacts(request):
        contacts = Contact.objects.all().order_by('-created_at')
        return render(request, "ContactList", {'contacts': contacts})

    def create_contact(request):
        errors = {}
        if request.method == 'POST':
            data = json.loads(request.body)
            if not data.get('name'):
                errors['name'] = "Le nom est requis."
            if not data.get('email'):
                errors['email'] = "L'email est requis."
            if not data.get('message'):
                errors['message'] = "Le message est requis."
            if errors:
                return render(request, "ContactCreate", {'errors': errors})
            contact = Contact.objects.create(
                name=data.get('name'),
                email=data.get('email'),
                message=data.get('message'),
                cv=data.get('cv'),
            )
            return render(request, "ContactDetail", {'contact': contact})
        return render(request, "ContactCreate")
    
    def contact_detail(request, pk):
        contact = get_object_or_404(Contact, pk=pk)
        return render(request, "ContactDetail", {'contact': contact})
    
    def delete_contact(request, pk):
        contact = get_object_or_404(Contact, pk=pk)
        contact.delete()
        return render(request, "ContactList", {})
