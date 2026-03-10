from rest_framework.filters import OrderingFilter
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.viewsets import ModelViewSet

from students.filters import CourseFilter
from students.models import Course
from students.serializers import CourseSerializer
from students.permissions import IsAdminOrReadOnly


class CoursesViewSet(ModelViewSet):
    queryset = Course.objects.all().order_by("id")
    serializer_class = CourseSerializer
    filter_backends = (DjangoFilterBackend, OrderingFilter)
    filterset_class = CourseFilter
    ordering_fields = ("id", "name")
    ordering = ("id",)
    permission_classes = (IsAdminOrReadOnly,)

    @action(detail=True, methods=["post"])
    def add_to_favorites(self, request, pk=None):
        course = self.get_object()
        course.is_favorite = True
        course.save(update_fields=["is_favorite"])

        return Response(
            {"detail": "Course added to favorites"},
            status=status.HTTP_200_OK
        )

    @action(detail=True, methods=["delete"])
    def remove_from_favorites(self, request, pk=None):
        course = self.get_object()
        course.is_favorite = False
        course.save(update_fields=["is_favorite"])

        return Response(
            {"detail": "Course removed from favorites"},
            status=status.HTTP_204_NO_CONTENT
        )