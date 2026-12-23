import json

# Reference payload & expected schema for testing local n8n webhook at http://localhost:5678/webhook/notice
sample_payload = {
    "title": "Mid-Semester Lab Schedule Change",
    "body": "CS402 lab exam moved from Nov 10 to Nov 12 due to server maintenance."
}
expected_schema = {"urgency": "high", "summary": "CS402 lab exam rescheduled to Nov 12."}
print("Test Payload:", json.dumps(sample_payload))
print("Expected Agent Node Output:", json.dumps(expected_schema))
