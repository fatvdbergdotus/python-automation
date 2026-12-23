from prometheus_client import Counter, generate_latest
MESSAGES_PROCESSED = Counter("grid_messages_processed_total", "Valid readings persisted")
MESSAGES_INVALID = Counter("grid_messages_invalid_total", "Invalid readings sent to DLQ")
MESSAGES_DUPLICATE = Counter("grid_messages_duplicate_total", "Duplicate events ignored")

def metrics_response():
    return generate_latest()
