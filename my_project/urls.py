from django.contrib import admin
from django.urls import path, include
from .views import home, homeWithName
from EntrepriseApp.views import InscriptionView
from ExpeditionsApp.views_api import ExpeditionViewSet
from rest_framework.routers import DefaultRouter
from rest_framework.authtoken.views import obtain_auth_token
router = DefaultRouter()
router.register('expeditions', ExpeditionViewSet)

urlpatterns = [
    path('api/', include (router.urls)),
    path('api-auth/', include('rest_framework.urls')),
    path('api/auth/token/', obtain_auth_token),
    path("", home, name='homepage'),
    path('comptes/inscription/', InscriptionView.as_view(), name='inscription'),
    path('comptes/', include('django.contrib.auth.urls')),
    path("home/<str:nom>/", homeWithName, name='home_with_name'),
    path('admin/', admin.site.urls),
    path('expeditions/', include("ExpeditionsApp.urls")),
    path('vehicules/', include("VehiculesApp.urls")),
    path('entreprises/', include("EntrepriseApp.urls")),
    path('offres/', include("OffresApp.urls")),
]
