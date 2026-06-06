import requests
import logging
from django.conf import settings

logger = logging.getLogger(__name__)


class ValueSERPError(Exception):
    """Custom exception for ValueSERP API errors."""
    pass


class ValueSERPService:
    """Service class to interact with the ValueSERP API."""

    BASE_URL = "https://api.valueserp.com/search"

    def __init__(self, api_key=None):
        self.api_key = api_key or settings.VALUESERP_API_KEY
        if not self.api_key:
            raise ValueSERPError(
                "ValueSERP API key is not configured. "
                "Set the VALUESERP_API_KEY environment variable."
            )

    def search(self, query):
        """
        Send a search request to ValueSERP and return parsed results.

        Args:
            query (str): The search query string.

        Returns:
            dict: Contains 'query', 'results' list, and 'error' if any.
        """
        result = {
            "query": query,
            "results": [],
            "error": None,
        }

        try:
            params = {
                "api_key": self.api_key,
                "q": query,
                "num": 100,
            }

            response = requests.get(
                self.BASE_URL, params=params, timeout=30
            )

            if response.status_code == 401:
                result["error"] = (
                    "Invalid API key. Please check your API Key."
                )
                return result

            if response.status_code == 429:
                result["error"] = (
                    "API rate limit exceeded. Please try again later."
                )
                return result

            if response.status_code != 200:
                result["error"] = (
                    f"API returned status code {response.status_code}."
                )
                return result

            data = response.json()

            # Check for API-level errors
            if "request_info" in data:
                request_info = data["request_info"]
                if not request_info.get("success", True):
                    result["error"] = request_info.get(
                        "message", "API request failed."
                    )
                    return result

            # Extract organic results
            organic_results = data.get("organic_results", [])

            if not organic_results:
                result["error"] = f"No results found for '{query}'."
                return result

            for item in organic_results:
                result["results"].append(
                    {
                        "position": item.get("position", ""),
                        "title": item.get("title", "N/A"),
                        "link": item.get("link", "#"),
                        "domain": item.get("domain", ""),
                        "snippet": item.get("snippet", "No snippet available."),
                    }
                )

        except requests.exceptions.Timeout:
            result["error"] = (
                "Request timed out. The API server may be slow."
            )
        except requests.exceptions.ConnectionError:
            result["error"] = (
                "Could not connect to the ValueSERP API. "
                "Check your internet connection."
            )
        except requests.exceptions.RequestException as e:
            logger.exception("ValueSERP API request failed")
            result["error"] = f"Request failed: {str(e)}"
        except (ValueError, KeyError) as e:
            logger.exception("Failed to parse ValueSERP response")
            result["error"] = f"Failed to parse API response: {str(e)}"

        return result

    def search_multiple(self, queries):
        """
        Execute multiple search queries and return all results.

        Args:
            queries (list): List of query strings.

        Returns:
            list: List of result dicts from self.search().
        """
        all_results = []
        for query in queries:
            all_results.append(self.search(query))
        return all_results
