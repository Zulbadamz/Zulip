import re
from typing import Any

from django.http import HttpRequest
from django.views.debug import SafeExceptionReporterFilter
from typing_extensions import override


class ZulipExceptionReporterFilter(SafeExceptionReporterFilter):
    # Extend the default hidden settings pattern to include _SALT
    hidden_settings = re.compile(
        r"API|TOKEN|KEY|SECRET|PASS|SIGNATURE|HTTP_COOKIE|_SALT",
        flags=re.IGNORECASE,
    )

    # List of POST variables to mask in error reports
    SENSITIVE_POST_FIELDS = {
        "content",
        "secret",
        "password",
        "key",
        "api-key",
        "subject",
        "stream",
        "subscriptions",
        "to",
        "csrfmiddlewaretoken",
        "api_key",
        "realm_counts",
        "installation_counts",
    }

    @override
    def get_post_parameters(self, request: HttpRequest | None) -> dict[str, Any]:
        post_data = super().get_post_parameters(request)

        if not isinstance(post_data, dict):
            return {}

        # Mask sensitive fields
        return {
            key: "**********" if key in self.SENSITIVE_POST_FIELDS else value
            for key, value in post_data.items()
        }
