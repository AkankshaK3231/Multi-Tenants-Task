from django.shortcuts import render
from django.http import JsonResponse
from .models import Client, Domain

def signup_tenant(request):
    if request.method == 'POST':
        org_name = request.POST.get('name')
        schema_name = org_name.lower().replace(" ", "_")

        tenant = Client(schema_name=schema_name, name=org_name)
        tenant.save() 

        domain = Domain(domain=f"{schema_name}.localhost", tenant=tenant, is_primary=True)
        domain.save()

        return JsonResponse({'message': f'Tenant {org_name} created with schema {schema_name}'})
