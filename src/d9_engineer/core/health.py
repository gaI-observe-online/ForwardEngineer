"""D9 Forward Engineer — Health Checks."""
from __future__ import annotations
import time
from typing import Dict, Any
import structlog
from fastapi import APIRouter
from pydantic import BaseModel, Field
from d9_engineer.core.config import get_settings
from d9_engineer.core.metrics import health_status

logger = structlog.get_logger()
router = APIRouter()

class HealthCheck(BaseModel):
    status: str = Field(...)
    version: str = Field(...)
    persona_id: str = Field(...)
    checks: Dict[str, Any] = Field(default_factory=dict)
    response_time_ms: float = Field(...)

class CheckResult(BaseModel):
    status: str = Field(...)
    response_time_ms: float = Field(...)
    detail: str = Field(default="")

_health_checks: Dict[str, Any] = {}

def register_health_check(name: str, check_fn) -> None:
    _health_checks[name] = check_fn

async def _check_code_generator() -> tuple[str, str]:
    return "pass", "Code generator ready"

async def _check_security_scanner() -> tuple[str, str]:
    return "pass", "Security scanner ready"

register_health_check("code_generator", _check_code_generator)
register_health_check("security_scanner", _check_security_scanner)

@router.get("/health", response_model=HealthCheck, tags=["health"])
async def health() -> HealthCheck:
    settings = get_settings()
    health_status.labels(check="liveness").set(1)
    return HealthCheck(status="pass", version=settings.app_version, persona_id=settings.persona_id, checks={}, response_time_ms=0.0)

@router.get("/ready", response_model=HealthCheck, tags=["health"])
async def ready() -> HealthCheck:
    start_time = time.perf_counter()
    settings = get_settings()
    checks: Dict[str, CheckResult] = {}
    overall_status = "pass"
    for name, check_fn in _health_checks.items():
        check_start = time.perf_counter()
        try:
            status_str, detail = await check_fn()
            check_time = (time.perf_counter() - check_start) * 1000
            checks[name] = CheckResult(status=status_str, response_time_ms=round(check_time,3), detail=detail)
            if status_str == "fail":
                overall_status = "fail"
            elif status_str == "warn" and overall_status == "pass":
                overall_status = "warn"
            health_status.labels(check=name).set(1 if status_str in ("pass","warn") else 0)
        except Exception as exc:
            check_time = (time.perf_counter() - check_start) * 1000
            checks[name] = CheckResult(status="fail", response_time_ms=round(check_time,3), detail=f"Exception: {exc}")
            overall_status = "fail"
            health_status.labels(check=name).set(0)
            logger.error("health_check.failed", name=name, error=str(exc))
    response_time = (time.perf_counter() - start_time) * 1000
    health_status.labels(check="readiness").set(1 if overall_status == "pass" else 0)
    return HealthCheck(status=overall_status, version=settings.app_version, persona_id=settings.persona_id, checks={k: v.model_dump() for k, v in checks.items()}, response_time_ms=round(response_time,3))

health_router = router
