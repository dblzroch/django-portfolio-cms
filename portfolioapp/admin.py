"""Admin configuration for portfolioapp."""

from django.contrib import admin

from .models import Category, Project


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):  # type: ignore[type-arg]
    """Admin for Category model."""

    list_display = ["name", "slug"]
    prepopulated_fields = {"slug": ("name",)}
    search_fields = ["name"]


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):  # type: ignore[type-arg]
    """Admin for Project model."""

    list_display = [
        "title",
        "category",
        "is_featured",
        "is_published",
        "created_at",
    ]
    list_filter = ["is_featured", "is_published", "category"]
    search_fields = ["title", "description", "technologies"]
    prepopulated_fields = {"slug": ("title",)}
    readonly_fields = ["created_at", "updated_at"]
    fieldsets = (
        (
            None,
            {
                "fields": (
                    "title",
                    "slug",
                    "short_description",
                    "description",
                    "category",
                )
            },
        ),
        (
            "Links",
            {
                "fields": (
                    "github_url",
                    "demo_url",
                )
            },
        ),
        (
            "Media",
            {
                "fields": (
                    "image_url",
                    "technologies",
                )
            },
        ),
        (
            "Status",
            {
                "fields": (
                    "is_featured",
                    "is_published",
                    "created_at",
                    "updated_at",
                )
            },
        ),
    )
