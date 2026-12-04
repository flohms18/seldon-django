from django.shortcuts import render, redirect
from django.conf import settings
from django.core.paginator import Paginator
from .forms import ContactForm
from .models import Project
from django.core.mail import EmailMessage


# Full class strings so Tailwind picks them up when scanning this file.
CATEGORY_STYLES = {
    'AI': {'dot': 'bg-ai', 'chip': 'text-ai border-ai/35'},
    'Cloud': {'dot': 'bg-cloud', 'chip': 'text-cloud border-cloud/35'},
    'Data': {'dot': 'bg-data', 'chip': 'text-data border-data/35'},
}

def index(request):
    projects = Project.objects.prefetch_related('tag').order_by('id')
    page_obj = Paginator(projects, 5).get_page(request.GET.get('page'))
    page_obj.object_list = list(page_obj.object_list)
    for project in page_obj.object_list:
        project.style = CATEGORY_STYLES.get(project.category, {})

    category_names = Project.objects.order_by('category').values_list('category', flat=True).distinct()
    return render(request, 'index.html', {
        'page_obj': page_obj,
        'categories': [{'name': name, **CATEGORY_STYLES.get(name, {})} for name in category_names],
    })


def about(request):
    return render(request, 'about.html')


def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            data = form.cleaned_data
            body = (
                "Submitted through the contact form.\n"
                f"First name: {data['first_name']}\n"
                f"Last name: {data['last_name']}\n"
                f"Contact email (unverified): {data['email']}\n\n"
                f"Message:\n{data['message']}"
            )
            EmailMessage(
                subject=f"Contact form: {data['first_name']} {data['last_name']}",
                body=body,
                from_email=settings.DEFAULT_FROM_EMAIL,  # your address
                to=[settings.DEFAULT_FROM_EMAIL],             # where you receive it
                reply_to=[data['email']],                # "Reply" goes to the visitor
            ).send()
            return redirect('thanks')                    # Post/Redirect/Get
    else:
        form = ContactForm()                             # fixes the GET crash

    return render(request, 'contact.html', {
        'form': form,
        'contact_email': settings.DEFAULT_FROM_EMAIL,
    })


def thanks(request):
    return render(request, 'thanks.html')
