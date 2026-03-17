SEVERITY_ORDER = {
    "low": 1,
    "medium": 2,
    "high": 3,
}


def get_severity(config, finding_type):
    return config.get("severity", {}).get(finding_type, "low")


def severity_meets_threshold(severity, threshold):
    return SEVERITY_ORDER.get(severity, 0) >= SEVERITY_ORDER.get(threshold, 0)