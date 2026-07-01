"""D9 Forward Engineer — API Schemas."""
from __future__ import annotations
from typing import List, Optional, Dict, Any
from pydantic import BaseModel, Field

class CodeGenerateRequest(BaseModel):
    request_id: str = Field(...)
    description: str = Field(...)
    language: str = Field(...)
    test_framework: Optional[str] = Field(default="pytest")
    include_tests: bool = Field(default=True)
    security_harden: bool = Field(default=True)

class CodeGenerateResponse(BaseModel):
    request_id: str = Field(...)
    language: str = Field(...)
    code: str = Field(...)
    tests: Optional[str] = Field(default=None)
    security_notes: List[str] = Field(default_factory=list)
    generated_at: str = Field(...)

class APIDesignRequestSchema(BaseModel):
    request_id: str = Field(...)
    service_name: str = Field(...)
    endpoints: List[Dict[str, Any]] = Field(default_factory=list)
    style: str = Field(default="rest")

class APIDesignResponse(BaseModel):
    request_id: str = Field(...)
    open_api_spec: str = Field(...)
    implementation_guide: str = Field(...)
    generated_at: str = Field(...)
