"""Models for portfolioapp."""

from django.db import models


class Category(models.Model):
    """Project category (e.g. Web, Mobile, Data, DevOps)."""

    name = models.CharField(max_length=50, unique=True)  # type: ignore[var-annotated]
    slug = models.SlugField(max_length=50, unique=True)  # type: ignore[var-annotated]
    description = models.TextField(blank=True, default="")  # type: ignore[var-annotated]

    class Meta:
        verbose_name = "Category"
        verbose_name_plural = "Categories"
        ordering = ["name"]

    def __str__(self) -> str:
        return self.name  # type: ignore[no-any-return]


class Project(models.Model):
    """A portfolio project."""

    title = models.CharField(max_length=200)  # type: ignore[var-annotated]
    slug = models.SlugField(max_length=200, unique=True)  # type: ignore[var-annotated]
    description = models.TextField()  # type: ignore[var-annotated]
    short_description = models.CharField(max_length=300, blank=True, default="")  # type: ignore[var-annotated]
    category = models.ForeignKey(  # type: ignore[var-annotated]
        Category,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="projects",
    )
    github_url = models.URLField(blank=True, default="")  # type: ignore[var-annotated]
    demo_url = models.URLField(blank=True, default="")  # type: ignore[var-annotated]
    image_url = models.URLField(blank=True, default="")  # type: ignore[var-annotated]
    technologies = models.CharField(
        max_length=200,
        blank=True,
        default="",
        help_text="Comma-separated list of technologies (e.g. Python, Django)",
    )  # type: ignore[var-annotated]
    is_featured = models.BooleanField(default=False)  # type: ignore[var-annotated]
    is_published = models.BooleanField(default=True)  # type: ignore[var-annotated]
    created_at = models.DateTimeField(auto_now_add=True)  # type: ignore[var-annotated]
    updated_at = models.DateTimeField(auto_now=True)  # type: ignore[var-annotated]

    class Meta:
        verbose_name = "Project"
        verbose_name_plural = "Projects"
        ordering = ["-is_featured", "-created_at"]

    def __str__(self) -> str:
        return self.title  # type: ignore[no-any-return]

    def get_technologies_list(self) -> list[str]:
        """Return technologies as a list of stripped strings."""
        if not self.technologies:
            return []
        return [t.strip() for t in self.technologies.split(",") if t.strip()]
