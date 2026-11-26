"""Views for portfolioapp."""

from django.http import HttpRequest, HttpResponse
from django.shortcuts import get_object_or_404, render

from .models import Category, Project


def project_list(request: HttpRequest) -> HttpResponse:
    """List all published projects."""
    projects = Project.objects.filter(is_published=True).select_related("category")
    categories = Category.objects.all()
    return render(
        request,
        "portfolioapp/project_list.html",
        {
            "projects": projects,
            "categories": categories,
        },
    )


def project_detail(request: HttpRequest, slug: str) -> HttpResponse:
    """Show a single published project."""
    project = get_object_or_404(Project.objects.filter(is_published=True), slug=slug)
    return render(
        request,
        "portfolioapp/project_detail.html",
        {
            "project": project,
        },
    )
