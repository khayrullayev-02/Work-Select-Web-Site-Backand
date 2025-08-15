# from django.contrib import admin
# from django.urls import path, include
# from django.conf import settings
# from django.conf.urls.static import static
# # from rest_framework.routers import DefaultRouter
# # from careers.views import CareerProfileViewSet

# # router = DefaultRouter()
# # router.register(r'careers', CareerProfileViewSet, basename='careerprofile')

# urlpatterns = [
#     path('admin/', admin.site.urls),
#     path('api/accounts/', include('accounts.urls')),
#     path('api/', include('careers.urls')),
#     path('api/tests/', include('testsystem.urls')),
#     path('api/skills/', include('skills.urls')),
#     path('api/courses/', include('courses.urls')),
#     path("api/results/", include("results.urls")),
#     path('api/recommendations/', include('recommendations.urls')),

# ] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)



from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path, include, re_path
from rest_framework import permissions
from drf_yasg.views import get_schema_view
from drf_yasg import openapi

schema_view = get_schema_view(
    openapi.Info(
        title="Work Select API",
        default_version='v1',
        description="Work Select platformasi uchun API hujjatlari",
        terms_of_service="https://www.google.com/policies/terms/",
        contact=openapi.Contact(email="support@workselect.com"),
        license=openapi.License(name="BSD License"),
    ),
    public=True,
    permission_classes=[permissions.AllowAny],
)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/accounts/', include('accounts.urls')),
    path('api/', include('careers.urls')),
    path('api/tests/', include('testsystem.urls')),
    path('api/skills/', include('skills.urls')),
    path('api/courses/', include('courses.urls')),
    path("api/results/", include("results.urls")),
    path('api/recommendations/', include('recommendations.urls')),

    # Swagger UI
    re_path(r'^swagger(?P<format>\.json|\.yaml)$',
            schema_view.without_ui(cache_timeout=0), name='schema-json'),
    path('swagger/', schema_view.with_ui('swagger', cache_timeout=0), name='schema-swagger-ui'),
    path('redoc/', schema_view.with_ui('redoc', cache_timeout=0), name='schema-redoc'),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
