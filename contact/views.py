from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Contact


@login_required
def contact_list(request):
    contacts = Contact.objects.filter(user=request.user)
    return render(request, 'contact/contact_list.html', {'contacts': contacts})


@login_required
def create_contact(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        phone = request.POST.get('phone')
        photo = request.FILES.get('photo')

        if not name or not phone:
            return render(request, 'contact/create_contact.html', {'error': 'all fields necessary'})

        Contact.objects.create(
            name=name,
            phone=phone,
            photo=photo,
            user=request.user
        )
        return redirect('contact_list')

    return render(request, 'contact/create_contact.html', {'title': 'Create Contact'})


@login_required
def update_contact(request, pk):
    contact = Contact.objects.get(pk=pk)

    if request.user != contact.user:
        return render(request, 'contact/create_contact.html', {'error': 'You dont have permission'})

    if request.method == 'POST':
        name = request.POST.get('name')
        phone = request.POST.get('phone')

        if not name or not phone:
            return render(request, 'contact/create_contact.html', {'error': 'all fields necessary'})

        contact.name = name
        contact.phone = phone

        if request.FILES.get('photo'):
            contact.photo = request.FILES.get('photo')

        contact.save()
        return redirect('contact_list')

    return render(request, 'contact/create_contact.html', {'title': 'Update Contact', 'contact': contact})


@login_required
def delete_contact(request, pk):
    contact = Contact.objects.get(pk=pk)
    if request.user != contact.user:
        return render(request, 'contact/delete_contact.html', {'error': 'You dont have permission'})

    if request.method == 'POST':
        contact.delete()
        return redirect('contact_list')

    return render(request, 'contact/delete_contact.html', {'contact': contact})
