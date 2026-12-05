
import json
from pathlib import Path
from datetime import datetime

from rest_framework.views import APIView
from rest_framework.response import Response
from typing import override

from .serializer import IssueSerializer, ReporterSerializer
from .models import Issue, Reporter, CriticalIssue, LowPriorityIssue


# Resolve JSON files relative to this views.py file
BASE_DIR = Path(__file__).resolve().parent


def read_data(filename):
    file_path =filename

    with open(file_path, "r") as file:
        return json.load(file)


def write_data(filename, data):
    file_path = filename

    with open(file_path, "w") as file:
        json.dump(data, file, indent=4)


class IssueListCreateView(APIView):



    # GET /api/issues/
    def get(self, request):

        issues = read_data("issues.json")
        issue_id = request.GET.get("id")
        status = request.GET.get("status")
        print(issue_id, status)
        filtered_issue=issues
        if issue_id:
            filtered_issue = next(
                (item for item in issues if str(item["id"]) == issue_id),
                None
            )

            if filtered_issue is None:
                return Response(
                    {"error": "Issue not found"},
                )
            serializer = IssueSerializer(filtered_issue)
            return Response(serializer.data)
        if status is not None:

            filtered_issue = [
                item for item in issues
                if item["status"].lower() == status.lower()
            ]

        print(filtered_issue)
        serializer = IssueSerializer(filtered_issue, many=True)

        return Response(serializer.data)

    # POST /api/issues/
    def post(self, request):

        # 1. Validate incoming request
        serializer = IssueSerializer(data=request.data)

        if not serializer.is_valid():
            return Response(serializer.errors, status=400)

        data = serializer.validated_data.copy()

        # 2. Generate timestamp
        data["created_at"] = datetime.now().isoformat()

        # 3. Instantiate appropriate domain class
        if data["priority"] == "critical":
            issue = CriticalIssue(**data)

        elif data["priority"] == "low":
            issue = LowPriorityIssue(**data)

        else:
            issue = Issue(**data)

        # 4. Domain validation
        try:
            issue.validate()
        except ValueError as e:
            return Response({"error": str(e)}, status=400)
        print(data)
        # 5. Convert object to dictionary
        response_data = issue.to_dict()

        # 6. Persist in JSON
        issues = read_data("issues.json")
        issues.append(response_data)
        write_data("issues.json", issues)

        # 7. Add description to API response
        response_data["message"] = issue.describe()

        return Response(response_data, status=201)

class ReporterListCreateView(APIView):

    # GET /api/reporters/
    def get(self, request):
        reporter_id = request.GET.get("id")
        print(reporter_id)

        reporters = read_data("reporters.json")
        if reporter_id:
            reporter= next((item for item in reporters if str(item['id'])==reporter_id), None)
            if reporter is None:
                return Response(
                                    {"error": "Reporter not found"},
                                )
            serializer = ReporterSerializer(reporter)
            return Response(serializer.data)
        


        serializer = ReporterSerializer(reporters, many=True)

        return Response(serializer.data)

    # POST /api/reporters/
    def post(self, request):

        # 1. Validate incoming request
        serializer = ReporterSerializer(data=request.data)

        if not serializer.is_valid():
            return Response(serializer.errors)

        data = serializer.validated_data

        # 2. Create domain object
        reporter = Reporter(**data)

        # 3. Domain validation
        try:
            reporter.validate()
        except ValueError as e:
            return Response({"error": str(e)})

        # 4. Convert to dictionary
        response_data = reporter.to_dict()

        # 5. Persist
        reporters = read_data("reporters.json")
        reporters.append(response_data)
        write_data("reporters.json", reporters)

        return Response(response_data)
