"""
Django Admin for Celery task history and rerun.
Extends django_celery_results default with rerun action.
"""

import json

from django.contrib import admin, messages
from django_celery_results.models import TaskResult
from celery import current_app


# Unregister default so we can add rerun action
if TaskResult in admin.site._registry:
    admin.site.unregister(TaskResult)


@admin.register(TaskResult)
class TaskResultAdmin(admin.ModelAdmin):
    list_display = ["task_id", "task_name", "status", "date_created", "date_done"]
    list_filter = ["status", "task_name"]
    search_fields = ["task_id", "task_name"]
    readonly_fields = [
        "task_id", "task_name", "task_args", "task_kwargs",
        "status", "result", "date_created", "date_done", "traceback",
    ]
    date_hierarchy = "date_created"
    ordering = ["-date_created"]
    actions = ["rerun_task"]

    def has_add_permission(self, request):
        return False

    @admin.action(description="Rerun selected task(s)")
    def rerun_task(self, request, queryset):
        for tr in queryset:
            try:
                task = current_app.tasks.get(tr.task_name)
                raw_args = tr.task_args or "[]"
                raw_kwargs = tr.task_kwargs or "{}"
                args = json.loads(raw_args) if isinstance(raw_args, str) else list(raw_args or [])
                kwargs = json.loads(raw_kwargs) if isinstance(raw_kwargs, str) else dict(raw_kwargs or {})
                if not isinstance(args, list):
                    args = [args]
                task.apply_async(args=args, kwargs=kwargs)
                self.message_user(request, f"Queued rerun: {tr.task_name}", messages.SUCCESS)
            except Exception as e:
                self.message_user(request, f"Failed to rerun {tr.task_id}: {e}", messages.ERROR)
