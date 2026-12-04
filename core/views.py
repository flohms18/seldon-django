from django.shortcuts import render, redirect
from django.conf import settings
from django.core.paginator import Paginator
from .forms import ContactForm
from django.core.mail import EmailMessage
from django.utils.translation import gettext_lazy as _


# Full class strings so Tailwind picks them up when scanning this file.
CATEGORY_STYLES = {
    'AI': {'dot': 'bg-ai', 'chip': 'text-ai border-ai/35'},
    'Cloud': {'dot': 'bg-cloud', 'chip': 'text-cloud border-cloud/35'},
    'Data': {'dot': 'bg-data', 'chip': 'text-data border-data/35'},
}

PROJECTS = [
    {'title': 'RAG Film Search', 'tagline': _('Find a film by describing it, not by its title.'), 'category': 'AI', 'tags': ['RAG', 'FastAPI', 'TMDB']},
    {'title': 'Alinéa', 'tagline': _('HR assistant grounded in the Syntec collective agreement.'), 'category': 'AI', 'tags': ['RAG', 'LLM']},
    {'title': 'OpenClaw', 'tagline': _('Turns my Outlook newsletters into digests.'), 'category': 'AI', 'tags': ['Agents', 'MCP', 'Graph API']},
    {'title': 'Référent IA', 'tagline': _('Low-code AI onboarding agent.'), 'category': 'AI', 'tags': ['Agents', 'n8n']},
    {'title': 'Albus', 'tagline': _('My personal AI assistant.'), 'category': 'AI', 'tags': ['LLM', 'Assistant']},
    {'title': '[Cloud project]', 'tagline': '[One-line description]', 'category': 'Cloud', 'tags': ['[Tag]', '[Tag]']},
    {'title': "Vélib' Rebalancing", 'tagline': _("Rebalancing Vélib' stations from open data."), 'category': 'Data', 'tags': ['DuckDB', 'Open data']},
    {'title': 'Crypto Pipeline', 'tagline': _('Hourly top-100 crypto ETL.'), 'category': 'Data', 'tags': ['Airflow', 'dbt', 'PostgreSQL']},
    {'title': 'Pandry', 'tagline': _('Clean messy CSV files in a few clicks.'), 'category': 'Data', 'tags': ['Streamlit', 'Pandas']},
]


def index(request):
    projects = [
        {'demo_url': '#', 'github_url': '#', 'article_url': '#', **p, **CATEGORY_STYLES[p['category']]}
        for p in PROJECTS
    ]
    paginator = Paginator(projects, 5)
    page_obj = paginator.get_page(request.GET.get('page'))
    return render(request, 'index.html', {
        'page_obj': page_obj,
        'categories': [{'name': name, **style} for name, style in CATEGORY_STYLES.items()],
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
