from rest_framework.routers import DefaultRouter
from .api_views import (
    FirePolicyViewSet,
    MarineCoverNoteViewSet,
    FireEndorsementViewSet
)

router = DefaultRouter()
router.register("fire-policy", FirePolicyViewSet)
router.register("marinecovernote", MarineCoverNoteViewSet)
router.register("endorsement", FireEndorsementViewSet)

urlpatterns = router.urls