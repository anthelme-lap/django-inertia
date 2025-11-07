from django.shortcuts import render
from partners.models import Partners


class PartnersView:
    def list_partners(request):
        partners = Partners.objects.all().order_by('-created_at')
        return render(request, "PartnersList.html", {'partners': partners})
    
    def edit_partner(request, pk):
        partner = Partners.objects.get(pk=pk)
        if request.method == 'POST':
            data = request.POST
            partner.name = data.get('name')
            partner.description = data.get('description')
            partner.website = data.get('website')
            partner.save()
            return render(request, "PartnerDetail.html", {'partner': partner})
        return render(request, "PartnerEdit.html", {'partner': partner})
    
    
    def create_partner(request):
        errors = {}
        if request.method == 'POST':
            data = request.POST
            if not data.get('name'):
                errors['name'] = "Le nom est requis."
            if not data.get('description'):
                errors['description'] = "La description est requise."
            if errors:
                return render(request, "PartnerCreate.html", {'errors': errors})
            partner = Partners.objects.create(
                name=data.get('name'),
                description=data.get('description'),
                website=data.get('website'),
            )
            return render(request, "PartnerDetail.html", {'partner': partner})
        return render(request, "PartnerCreate.html")
    
    
    
    def delete_partner(request, pk):
        partner = Partners.objects.get(pk=pk)
        partner.delete()
        return render(request, "PartnersList.html", {})