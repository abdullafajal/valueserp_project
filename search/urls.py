from django.urls import path
from . import views

app_name = "search"

urlpatterns = [
    # Frontend page
    path("", views.SearchPageView.as_view(), name="home"),
    # DRF API endpoints
    path("api/search/", views.SearchAPIView.as_view(), name="api_search"),
    path(
        "api/search/download-csv/",
        views.DownloadCSVAPIView.as_view(),
        name="api_download_csv",
    ),
]
