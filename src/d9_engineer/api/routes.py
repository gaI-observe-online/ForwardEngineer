"""D9 Forward Engineer — API Routes."""
from __future__ import annotations
import time
from typing import Optional
from datetime import datetime
import structlog
from fastapi import APIRouter, Depends, HTTPException, status
from d9_engineer.api.schemas import *
from d9_engineer.core.auth import User, require_scope
from d9_engineer.core.metrics import record_request_latency, record_code_generated, record_tests_generated, record_api_design
from d9_engineer.domain.code_logic import ForwardEngineer
from d9_engineer.domain.code_models import CodeRequest, APIDesignRequest

logger = structlog.get_logger()
router = APIRouter()

_engineer: Optional[ForwardEngineer] = None

async def _get_engineer() -> ForwardEngineer:
    global _engineer
    if _engineer is None:
        _engineer = ForwardEngineer()
    return _engineer

@router.post("/code/generate", response_model=CodeGenerateResponse)
async def generate_code(request: CodeGenerateRequest, user: User = Depends(require_scope("code"))) -> CodeGenerateResponse:
    start_time = time.perf_counter()
    engineer = await _get_engineer()
    code_request = CodeRequest(
        request_id=request.request_id,
        description=request.description,
        language=request.language,
        test_framework=request.test_framework,
        include_tests=request.include_tests,
        security_harden=request.security_harden
    )
    result = engineer.generate_code(code_request)
    record_request_latency("/code/generate", "POST", time.perf_counter() - start_time)
    record_code_generated(request.language, "function")
    if result.tests:
        record_tests_generated(request.test_framework or "pytest")
    return CodeGenerateResponse(
        request_id=result.request_id,
        language=result.language,
        code=result.code,
        tests=result.tests,
        security_notes=result.security_notes,
        generated_at=result.generated_at
    )

@router.post("/api/design", response_model=APIDesignResponse)
async def design_api(request: APIDesignRequestSchema, user: User = Depends(require_scope("code"))) -> APIDesignResponse:
    start_time = time.perf_counter()
    engineer = await _get_engineer()
    api_request = APIDesignRequest(
        request_id=request.request_id,
        service_name=request.service_name,
        endpoints=request.endpoints,
        style=request.style
    )
    result = engineer.design_api(api_request)
    record_request_latency("/api/design", "POST", time.perf_counter() - start_time)
    record_api_design(request.style)
    return APIDesignResponse(
        request_id=result.request_id,
        open_api_spec=result.open_api_spec,
        implementation_guide=result.implementation_guide,
        generated_at=result.generated_at
    )

@router.get("/languages")
async def list_languages(user: User = Depends(require_scope("read"))) -> List[str]:
    return ["python", "javascript", "java", "go", "rust", "typescript"]
