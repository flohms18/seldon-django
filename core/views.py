from django.shortcuts import render
from django.core.paginator import Paginator
from django.contrib import messages
from django.core.mail import send_mail
from django.shortcuts import redirect, render
from django.conf import settings
from .forms import ContactForm


# Full class strings so Tailwind picks them up when scanning this file.
CATEGORY_STYLES = {
    'AI': {'dot': 'bg-ai', 'chip': 'text-ai border-ai/35'},
    'Cloud': {'dot': 'bg-cloud', 'chip': 'text-cloud border-cloud/35'},
    'Data': {'dot': 'bg-data', 'chip': 'text-data border-data/35'},
}

PROJECTS = [
    {'title': 'RAG Film Search', 'tagline': 'Find a film by describing it, not by its title.', 'category': 'AI', 'tags': ['RAG', 'FastAPI', 'TMDB']},
    {'title': 'Alinéa', 'tagline': 'HR assistant grounded in the Syntec collective agreement.', 'category': 'AI', 'tags': ['RAG', 'LLM']},
    {'title': 'OpenClaw', 'tagline': 'Turns my Outlook newsletters into digests.', 'category': 'AI', 'tags': ['Agents', 'MCP', 'Graph API']},
    {'title': 'Référent IA', 'tagline': 'Low-code AI onboarding agent.', 'category': 'AI', 'tags': ['Agents', 'n8n']},
    {'title': 'Albus', 'tagline': 'My personal AI assistant.', 'category': 'AI', 'tags': ['LLM', 'Assistant']},
    {'title': '[Cloud project]', 'tagline': '[One-line description]', 'category': 'Cloud', 'tags': ['[Tag]', '[Tag]']},
    {'title': "Vélib' Rebalancing", 'tagline': "Rebalancing Vélib' stations from open data.", 'category': 'Data', 'tags': ['DuckDB', 'Open data']},
    {'title': 'Crypto Pipeline', 'tagline': 'Hourly top-100 crypto ETL.', 'category': 'Data', 'tags': ['Airflow', 'dbt', 'PostgreSQL']},
    {'title': 'Pandry', 'tagline': 'Clean messy CSV files in a few clicks.', 'category': 'Data', 'tags': ['Streamlit', 'Pandas']},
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
    return render(request, 'contact.html')
