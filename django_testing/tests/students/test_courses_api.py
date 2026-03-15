import pytest
from django.urls import reverse
from django.contrib.auth.models import User
from rest_framework.test import APIClient
from model_bakery import baker

from students.models import Course, Student


@pytest.fixture
def api_client():
    return APIClient()


@pytest.fixture
def admin_client(api_client):
    user = User.objects.create_superuser(
        username="admin",
        password="admin"
    )
    api_client.force_authenticate(user=user)
    return api_client


@pytest.fixture
def course_factory():
    def factory(**kwargs):
        return baker.make(Course, **kwargs)
    return factory


@pytest.fixture
def student_factory():
    def factory(**kwargs):
        return baker.make(Student, **kwargs)
    return factory


@pytest.mark.django_db
def test_retrieve_course(api_client, course_factory):
    course = course_factory()

    url = reverse("courses-detail", args=[course.id])
    response = api_client.get(url)

    assert response.status_code == 200
    data = response.json()

    assert data["id"] == course.id
    assert data["name"] == course.name


@pytest.mark.django_db
def test_list_courses(api_client, course_factory):
    course_factory(_quantity=3)

    url = reverse("courses-list")
    response = api_client.get(url)

    assert response.status_code == 200

    data = response.json()["results"]
    assert len(data) == 3


@pytest.mark.django_db
def test_filter_courses_by_id(api_client, course_factory):
    course1 = course_factory()
    course_factory()

    url = reverse("courses-list")
    response = api_client.get(url, {"id": course1.id})

    assert response.status_code == 200

    data = response.json()["results"]
    assert len(data) == 1
    assert data[0]["id"] == course1.id


@pytest.mark.django_db
def test_filter_courses_by_name(api_client, course_factory):
    course_factory(name="Python")
    course_factory(name="Django")

    url = reverse("courses-list")
    response = api_client.get(url, {"name": "Python"})

    assert response.status_code == 200

    data = response.json()["results"]
    assert len(data) == 1
    assert data[0]["name"] == "Python"


@pytest.mark.django_db
def test_create_course(admin_client):
    url = reverse("courses-list")

    data = {"name": "New Course"}

    response = admin_client.post(url, data)

    assert response.status_code == 201
    assert response.json()["name"] == "New Course"


@pytest.mark.django_db
def test_update_course(admin_client, course_factory):
    course = course_factory()

    url = reverse("courses-detail", args=[course.id])
    data = {"name": "Updated Course"}

    response = admin_client.patch(url, data)

    assert response.status_code == 200
    assert response.json()["name"] == "Updated Course"


@pytest.mark.django_db
def test_delete_course(admin_client, course_factory):
    course = course_factory()

    url = reverse("courses-detail", args=[course.id])
    response = admin_client.delete(url)

    assert response.status_code == 204