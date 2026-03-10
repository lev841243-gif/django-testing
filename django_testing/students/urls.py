from rest_framework.routers import DefaultRouter
from students.views import CoursesViewSet

router = DefaultRouter()
router.register(r'courses', CoursesViewSet)

urlpatterns = router.urls