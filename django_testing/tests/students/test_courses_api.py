import pytest
from django.urls import reverse


def get_courses_list(client, params=None):
    url = reverse("courses-list")
    return client.get(url, params)


def get_course_detail(client, course_id):
    url = reverse("courses-detail", args=[course_id])
    return client.get(url)


def create_course(client, data):
    url = reverse("courses-list")
    return client.post(url, data)


def update_course(client, course_id, data):
    url = reverse("courses-detail", args=[course_id])
    return client.patch(url, data)


def delete_course(client, course_id):
    url = reverse("courses-detail", args=[course_id])
    return client.delete(url)


@pytest.mark.django_db
def test_retrieve_course(api_client, course_factory):
    # Arrange
    course = course_factory()

    # Act
    response = get_course_detail(api_client, course.id)

    # Assert
    assert response.status_code == 200
    data = response.json()

    assert data["id"] == course.id
    assert data["name"] == course.name


@pytest.mark.django_db
def test_list_courses(api_client, course_factory):
    # Arrange
    course_factory(_quantity=3)

    # Act
    response = get_courses_list(api_client)

    # Assert
    assert response.status_code == 200
    assert len(response.json()["results"]) == 3


@pytest.mark.django_db
def test_filter_courses_by_id(api_client, course_factory):
    # Arrange
    course1 = course_factory()
    course_factory()

    # Act
    response = get_courses_list(api_client, {"id": course1.id})

    # Assert
    data = response.json()["results"]

    assert response.status_code == 200
    assert len(data) == 1
    assert data[0]["id"] == course1.id


@pytest.mark.django_db
def test_filter_courses_by_name(api_client, course_factory):
    # Arrange
    course_factory(name="Python")
    course_factory(name="Django")

    # Act
    response = get_courses_list(api_client, {"name": "Python"})

    # Assert
    data = response.json()["results"]

    assert response.status_code == 200
    assert len(data) == 1
    assert data[0]["name"] == "Python"


@pytest.mark.django_db
def test_create_course(admin_client):
    # Act
    response = create_course(admin_client, {"name": "New Course"})

    # Assert
    assert response.status_code == 201
    assert response.json()["name"] == "New Course"


@pytest.mark.django_db
def test_update_course(admin_client, course_factory):
    # Arrange
    course = course_factory()

    # Act
    response = update_course(
        admin_client,
        course.id,
        {"name": "Updated Course"}
    )

    # Assert
    assert response.status_code == 200
    assert response.json()["name"] == "Updated Course"


@pytest.mark.django_db
def test_delete_course(admin_client, course_factory):
    # Arrange
    course = course_factory()

    # Act
    response = delete_course(admin_client, course.id)

    # Assert
    assert response.status_code == 204