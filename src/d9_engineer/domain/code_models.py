"""D9 Forward Engineer — Domain Models."""
from __future__ import annotations
from typing import List, Optional, Dict, Any
from pydantic import BaseModel, Field

class CodeRequest(BaseModel):
    request_id: str = Field(...)
    description: str = Field(...)
    language: str = Field(...)
    test_framework: Optional[str] = Field(default="pytest")
    include_tests: bool = Field(default=True)
    security_harden: bool = Field(default=True)
    metadata: Optional[Dict[str, Any]] = Field(default=None)

class CodeResponse(BaseModel):
    request_id: str = Field(...)
    language: str = Field(...)
    code: str = Field(...)
    tests: Optional[str] = Field(default=None)
    security_notes: List[str] = Field(default_factory=list)
    generated_at: str = Field(...)

class APIDesignRequest(BaseModel):
    request_id: str = Field(...)
    service_name: str = Field(...)
    endpoints: List[Dict[str, Any]] = Field(default_factory=list)
    style: str = Field(default="rest")

class APIDesignResponse(BaseModel):
    request_id: str = Field(...)
    open_api_spec: str = Field(...)
    implementation_guide: str = Field(...)
    generated_at: str = Field(...)
