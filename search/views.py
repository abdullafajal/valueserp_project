import csv
import json
import logging

from django.http import StreamingHttpResponse
from django.views.generic import TemplateView

from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from drf_spectacular.utils import extend_schema, OpenApiResponse

from .serializers import SearchQuerySerializer, QueryResultSerializer
from .services import ValueSERPService, ValueSERPError

logger = logging.getLogger(__name__)


# ──────────────────────────────────────────────
# Frontend View (serves the Tabler + Tabulator page)
# ──────────────────────────────────────────────
class SearchPageView(TemplateView):
    """Serves the single-page search UI."""
    template_name = "search/home.html"


# ──────────────────────────────────────────────
# DRF API Views
# ──────────────────────────────────────────────
class SearchAPIView(APIView):
    """
    POST /api/search/
    Accepts a list of queries and returns ValueSERP results for each.
    """

    @extend_schema(
        request=SearchQuerySerializer,
        responses={
            200: QueryResultSerializer(many=True),
            400: OpenApiResponse(description="Validation error"),
            503: OpenApiResponse(description="API key not configured"),
        },
        summary="Search multiple queries",
        description="Send 1–5 search queries to ValueSERP and receive organic results for each.",
        tags=["Search"],
    )
    def post(self, request):
        serializer = SearchQuerySerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        queries = serializer.validated_data["queries"]

        try:
            service = ValueSERPService()
        except ValueSERPError as e:
            return Response(
                {"detail": str(e)},
                status=status.HTTP_503_SERVICE_UNAVAILABLE,
            )

        all_results = service.search_multiple(queries)

        # Store in session for CSV download
        request.session["search_results"] = json.dumps(all_results)

        out = QueryResultSerializer(all_results, many=True)
        return Response(out.data, status=status.HTTP_200_OK)


class Echo:
    """Pseudo-buffer for csv.writer — enables streaming."""

    def write(self, value):
        return value


class DownloadCSVAPIView(APIView):
    """
    GET /api/search/download-csv/
    Stream the most recent search results as a CSV file.
    """

    @extend_schema(
        responses={
            200: OpenApiResponse(description="CSV file stream"),
            400: OpenApiResponse(description="No results available"),
        },
        summary="Download CSV",
        description="Export the latest session search results as a streaming CSV download.",
        tags=["Search"],
    )
    def get(self, request):
        raw = request.session.get("search_results")
        if not raw:
            return Response(
                {"detail": "No search results to export. Perform a search first."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        all_results = json.loads(raw)

        pseudo_buffer = Echo()
        writer = csv.writer(pseudo_buffer)

        def csv_rows():
            yield writer.writerow(
                ["Query", "Position", "Title", "Link", "Domain", "Snippet"]
            )
            for query_result in all_results:
                query = query_result.get("query", "")
                error = query_result.get("error")
                results = query_result.get("results", [])

                if error and not results:
                    yield writer.writerow(
                        [query, "", f"Error: {error}", "", "", ""]
                    )
                else:
                    for item in results:
                        yield writer.writerow(
                            [
                                query,
                                item.get("position", ""),
                                item.get("title", ""),
                                item.get("link", ""),
                                item.get("domain", ""),
                                item.get("snippet", ""),
                            ]
                        )

        response = StreamingHttpResponse(
            csv_rows(), content_type="text/csv"
        )
        response["Content-Disposition"] = 'attachment; filename="search_results.csv"'
        return response
