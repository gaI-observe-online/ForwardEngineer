"""D9 Forward Engineer — Metrics."""
from __future__ import annotations
from prometheus_client import Counter, Histogram, Gauge, generate_latest, CONTENT_TYPE_LATEST
from fastapi import APIRouter, Response

router = APIRouter()
request_latency = Histogram("d9_engineer_request_latency_seconds", "Request latency", ["path","method"], buckets=[0.001,0.005,0.01,0.025,0.05,0.1,0.25,0.5,1.0,2.5,5.0,10.0])
request_count = Counter("d9_engineer_requests_total", "Total requests", ["path","method","status_code"])
code_generation_latency = Histogram("d9_engineer_code_generation_latency_seconds", "Code generation latency", buckets=[0.1,0.5,1.0,2.5,5.0,10.0,30.0])
code_generated = Counter("d9_engineer_code_generated_total", "Code generated", ["language","type"])
tests_generated = Counter("d9_engineer_tests_generated_total", "Tests generated", ["framework"])
api_designs = Counter("d9_engineer_api_designs_total", "API designs", ["style"])
security_fixes = Counter("d9_engineer_security_fixes_total", "Security fixes applied", ["severity"])
health_status = Gauge("d9_engineer_health_status", "Health status", ["check"])

def record_request_latency(path: str, method: str, latency: float) -> None:
    request_latency.labels(path=path, method=method).observe(latency)

def record_code_generated(language: str, code_type: str) -> None:
    code_generated.labels(language=language, type=code_type).inc()

def record_tests_generated(framework: str) -> None:
    tests_generated.labels(framework=framework).inc()

def record_api_design(style: str) -> None:
    api_designs.labels(style=style).inc()

metrics_router = APIRouter()
@metrics_router.get("/metrics", include_in_schema=False)
async def metrics() -> Response:
    return Response(content=generate_latest(), media_type=CONTENT_TYPE_LATEST)
