from rest_framework.routers import DefaultRouter
from django.urls import path
from .views import ProviderViewSet,ProviderAvailabilityView

router = DefaultRouter()

router.register(
    'providers',
    ProviderViewSet,
    basename='provider'
)

urlpatterns = router.urls
urlpatterns = router.urls + [
    path(
        'availability/',
        ProviderAvailabilityView.as_view(),
        name='provider-availability'
    )
]