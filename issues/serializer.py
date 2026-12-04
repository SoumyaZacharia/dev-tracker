from datetime import datetime
from rest_framework import serializers
from .models import Issue, Reporter, CriticalIssue, LowPriorityIssue


class ReporterSerializer(serializers.Serializer):
    id = serializers.IntegerField(read_only=True)
    name = serializers.CharField(max_length=200)
    email = serializers.EmailField()
    team = serializers.CharField(max_length=100)

    def create(self, validated_data):
        return Reporter.objects.create(**validated_data)

    def validate_team(self, value):
        normalized = value.strip().lower()
        allowed_teams = {"backend", "frontend", "devops"}
        if normalized not in allowed_teams:
            raise serializers.ValidationError(
                f"Team must be one of: {', '.join(sorted(allowed_teams))}."
            )
        return normalized


class IssueSerializer(serializers.Serializer):
    STATUS_CHOICES = ["open", "in_progress", "resolved", "closed"]
    PRIORITY_CHOICES = ["low", "medium", "high", "critical"]

    id = serializers.IntegerField()
    title = serializers.CharField(max_length=200)
    description = serializers.CharField()
    status = serializers.ChoiceField(choices=STATUS_CHOICES, default="open")
    priority = serializers.ChoiceField(choices=PRIORITY_CHOICES, default="medium")
    reporter_id = serializers.IntegerField()
    created_at = serializers.CharField(required=False, allow_blank=True)

    def validate(self, attrs):
        if not attrs.get("created_at"):
            attrs["created_at"] = str(datetime.now())
        return attrs

    def create(self, validated_data):
        if not validated_data.get("created_at"):
            validated_data["created_at"] = str(datetime.now())
        return Issue.objects.create(**validated_data)