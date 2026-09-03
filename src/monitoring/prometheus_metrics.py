from prometheus_client import Counter, Gauge, start_http_server


# ============================================================
# VALIDATION METRICS
# ============================================================

validation_runs_total = Counter(
    "validation_runs_total",
    "Total number of validation runs"
)

validation_failures_total = Counter(
    "validation_failures_total",
    "Total number of validation runs that failed"
)


# ============================================================
# DRIFT METRICS
# ============================================================

drift_detection_runs_total = Counter(
    "drift_detection_runs_total",
    "Total number of drift detection runs"
)

drift_detected_total = Counter(
    "drift_detected_total",
    "Total number of runs where drift was detected"
)

drift_score = Gauge(
    "drift_score",
    "Latest drift score"
)


# ============================================================
# SEMANTIC MONITORING METRICS
# ============================================================

semantic_monitoring_runs_total = Counter(
    "semantic_monitoring_runs_total",
    "Total number of semantic monitoring runs"
)

semantic_breaks_total = Counter(
    "semantic_breaks_total",
    "Total number of semantic breaks detected"
)


# ============================================================
# AI EXPLANATION METRICS
# ============================================================

ai_explanations_generated_total = Counter(
    "ai_explanations_generated_total",
    "Total number of AI explanations generated"
)


# ============================================================
# HELPER FUNCTIONS
# ============================================================

def record_validation_result(status: str):

    validation_runs_total.inc()

    if status.upper() == "FAIL":
        validation_failures_total.inc()


def record_drift_result(
    drift_detected: bool,
    score: float
):

    drift_detection_runs_total.inc()

    drift_score.set(float(score))

    if drift_detected:
        drift_detected_total.inc()


def record_semantic_result(
    semantic_break: bool
):

    semantic_monitoring_runs_total.inc()

    if semantic_break:
        semantic_breaks_total.inc()


def record_ai_explanation():

    ai_explanations_generated_total.inc()


# ============================================================
# PROMETHEUS SERVER
# ============================================================

def start_metrics_server(
    port: int = 8000
):

    start_http_server(port)

    print(
        f"Prometheus metrics server started on port {port}"
    )