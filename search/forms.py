from django import forms


class SearchForm(forms.Form):
    """Form for accepting up to 5 search queries."""

    query_1 = forms.CharField(
        max_length=200,
        required=True,
        widget=forms.TextInput(
            attrs={
                "class": "form-control",
                "placeholder": "e.g. Python Django tutorial",
                "id": "query_1",
            }
        ),
        label="Search Query 1",
    )
    query_2 = forms.CharField(
        max_length=200,
        required=False,
        widget=forms.TextInput(
            attrs={
                "class": "form-control",
                "placeholder": "e.g. REST API best practices",
                "id": "query_2",
            }
        ),
        label="Search Query 2",
    )
    query_3 = forms.CharField(
        max_length=200,
        required=False,
        widget=forms.TextInput(
            attrs={
                "class": "form-control",
                "placeholder": "e.g. Machine learning basics",
                "id": "query_3",
            }
        ),
        label="Search Query 3",
    )
    query_4 = forms.CharField(
        max_length=200,
        required=False,
        widget=forms.TextInput(
            attrs={
                "class": "form-control",
                "placeholder": "e.g. Cloud computing AWS",
                "id": "query_4",
            }
        ),
        label="Search Query 4",
    )
    query_5 = forms.CharField(
        max_length=200,
        required=False,
        widget=forms.TextInput(
            attrs={
                "class": "form-control",
                "placeholder": "e.g. Data visualization tools",
                "id": "query_5",
            }
        ),
        label="Search Query 5",
    )

    def get_queries(self):
        """Return a list of non-empty, stripped queries."""
        queries = []
        for i in range(1, 6):
            query = self.cleaned_data.get(f"query_{i}", "").strip()
            if query:
                queries.append(query)
        return queries

    def clean(self):
        """Ensure at least one query is provided."""
        cleaned_data = super().clean()
        has_query = any(
            cleaned_data.get(f"query_{i}", "").strip() for i in range(1, 6)
        )
        if not has_query:
            raise forms.ValidationError(
                "Please enter at least one search query."
            )
        return cleaned_data
