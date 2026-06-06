from rest_framework import serializers


class SearchQuerySerializer(serializers.Serializer):
    """Accepts a list of 1–5 search queries."""

    queries = serializers.ListField(
        child=serializers.CharField(max_length=200, allow_blank=False),
        min_length=1,
        max_length=5,
        help_text="List of 1–5 search query strings.",
    )

    def validate_queries(self, value):
        """Strip whitespace and remove empty strings."""
        cleaned = [q.strip() for q in value if q.strip()]
        if not cleaned:
            raise serializers.ValidationError(
                "At least one non-empty query is required."
            )
        if len(cleaned) > 5:
            raise serializers.ValidationError(
                "A maximum of 5 queries is allowed."
            )
        return cleaned


class SearchResultItemSerializer(serializers.Serializer):
    """A single organic search result."""

    position = serializers.IntegerField(help_text="Result position on the page.")
    title = serializers.CharField(help_text="Page title.")
    link = serializers.URLField(help_text="URL of the result.")
    domain = serializers.CharField(help_text="Domain of the result.")
    snippet = serializers.CharField(help_text="Text snippet / description.")


class QueryResultSerializer(serializers.Serializer):
    """Results for a single query — may include an error."""

    query = serializers.CharField(help_text="The original search query.")
    results = SearchResultItemSerializer(many=True, help_text="Organic results list.")
    error = serializers.CharField(
        allow_null=True, required=False, help_text="Error message, if any."
    )
