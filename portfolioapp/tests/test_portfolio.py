"""Tests for portfolioapp models and views."""

from django.test import Client, TestCase
from django.urls import reverse

from portfolioapp.models import Category, Project


class CategoryModelTest(TestCase):
    """Tests for the Category model."""

    def test_create_category(self) -> None:
        """Category can be created and stringified."""
        cat = Category.objects.create(
            name="Web Development",
            slug="web-development",
            description="Web projects",
        )
        self.assertEqual(str(cat), "Web Development")
        self.assertEqual(cat.slug, "web-development")


class ProjectModelTest(TestCase):
    """Tests for the Project model."""

    def setUp(self) -> None:
        self.category = Category.objects.create(name="Python", slug="python")

    def test_create_project(self) -> None:
        """Project can be created with all fields."""
        project = Project.objects.create(
            title="My Portfolio",
            slug="my-portfolio",
            description="A Django portfolio site.",
            short_description="Django portfolio",
            category=self.category,
            github_url="https://github.com/dblzroch/portfolio",
            demo_url="https://portfolio.example.com",
            technologies="Python, Django, HTML",
            is_featured=True,
            is_published=True,
        )
        self.assertEqual(str(project), "My Portfolio")
        self.assertEqual(project.category, self.category)
        self.assertTrue(project.is_featured)
        self.assertTrue(project.is_published)
        self.assertEqual(
            project.get_technologies_list(),
            ["Python", "Django", "HTML"],
        )

    def test_get_technologies_list_empty(self) -> None:
        """get_technologies_list returns empty list when no technologies."""
        project = Project.objects.create(
            title="No Tech",
            slug="no-tech",
            description="No technologies here.",
            technologies="",
        )
        self.assertEqual(project.get_technologies_list(), [])

    def test_project_ordering(self) -> None:
        """Projects are ordered by featured first, then created_at desc."""
        p1 = Project.objects.create(
            title="Old Featured",
            slug="old-featured",
            description="Old.",
            is_featured=True,
        )
        p2 = Project.objects.create(
            title="New Featured",
            slug="new-featured",
            description="New.",
            is_featured=True,
        )
        projects = list(Project.objects.all())
        self.assertEqual(projects[0], p2)
        self.assertEqual(projects[1], p1)


class ProjectListViewTest(TestCase):
    """Tests for the project list view."""

    def setUp(self) -> None:
        self.client = Client()
        self.category = Category.objects.create(name="Web", slug="web")
        self.published = Project.objects.create(
            title="Published Project",
            slug="published-project",
            description="A published project.",
            category=self.category,
            is_published=True,
        )
        self.unpublished = Project.objects.create(
            title="Unpublished Project",
            slug="unpublished-project",
            description="Not published.",
            category=self.category,
            is_published=False,
        )

    def test_list_shows_only_published(self) -> None:
        """Only published projects appear in the list."""
        response = self.client.get(reverse("portfolioapp:project_list"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Published Project")
        self.assertNotContains(response, "Unpublished Project")
        self.assertEqual(len(response.context["projects"]), 1)

    def test_list_uses_correct_template(self) -> None:
        """List view uses project_list.html template."""
        response = self.client.get(reverse("portfolioapp:project_list"))
        self.assertTemplateUsed(response, "portfolioapp/project_list.html")


class ProjectDetailViewTest(TestCase):
    """Tests for the project detail view."""

    def setUp(self) -> None:
        self.client = Client()
        self.category = Category.objects.create(name="Web", slug="web")
        self.project = Project.objects.create(
            title="Detail Project",
            slug="detail-project",
            description="A project for detail view.",
            category=self.category,
            is_published=True,
        )

    def test_detail_shows_project(self) -> None:
        """Detail view shows the correct project."""
        response = self.client.get(
            reverse("portfolioapp:project_detail", args=["detail-project"])
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Detail Project")
        self.assertContains(response, "A project for detail view.")
        self.assertEqual(response.context["project"], self.project)

    def test_detail_404_for_unpublished(self) -> None:
        """Detail view returns 404 for unpublished project."""
        Project.objects.create(
            title="Hidden",
            slug="hidden",
            description="Hidden project.",
            is_published=False,
        )
        response = self.client.get(
            reverse("portfolioapp:project_detail", args=["hidden"])
        )
        self.assertEqual(response.status_code, 404)

    def test_detail_404_for_missing_slug(self) -> None:
        """Detail view returns 404 for non-existent slug."""
        response = self.client.get(
            reverse("portfolioapp:project_detail", args=["does-not-exist"])
        )
        self.assertEqual(response.status_code, 404)
