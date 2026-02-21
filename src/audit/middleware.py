"""
Middleware to record user actions in the audit log.
"""

from .models import AuditLog


class AuditMiddleware:
    """
    Records requests as audit log entries for authenticated users.
    Skips admin asset requests and health checks.
    """

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        response = self.get_response(request)
        self._maybe_log(request)
        return response

    def _maybe_log(self, request):
        if not self._should_log(request):
            return
        self._create_log(request)

    def _should_log(self, request):
        # Skip static/media
        path = request.path
        if path.startswith("/static/") or path.startswith("/media/"):
            return False
        if path == "/favicon.ico":
            return False
        # Optionally skip health checks
        if path in ("/health/", "/health"):
            return False
        return True

    def _create_log(self, request):
        user = getattr(request, "user", None)
        user_id = ""
        user_email = ""
        if user and user.is_authenticated:
            user_id = str(getattr(user, "id", "") or getattr(user, "oid", ""))
            user_email = getattr(user, "email", "") or getattr(user, "username", "")

        action = self._infer_action(request)
        if not action:
            return

        AuditLog.objects.create(
            user_id=user_id,
            user_email=user_email,
            action=action,
            resource_type=self._infer_resource_type(request),
            resource_id="",
            details={"path": request.path},
            ip_address=self._get_client_ip(request),
            user_agent=request.META.get("HTTP_USER_AGENT", "")[:512],
            request_path=request.path[:512],
            request_method=request.method,
        )

    def _infer_action(self, request):
        method = request.method.upper()
        if method == "GET":
            return "read"
        if method == "POST":
            return "submit" if "submit" in request.path.lower() else "create"
        if method in ("PUT", "PATCH"):
            return "update"
        if method == "DELETE":
            return "delete"
        return "read"

    def _infer_resource_type(self, request):
        path = request.path.strip("/").split("/")
        return path[0] if path else ""

    def _get_client_ip(self, request):
        xff = request.META.get("HTTP_X_FORWARDED_FOR")
        if xff:
            return xff.split(",")[0].strip()
        return request.META.get("REMOTE_ADDR")
