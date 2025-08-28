#!/usr/bin/env python3

from typing import Optional
from dataclasses import dataclass


@dataclass
class ApiMetrics:
    time_start: float
    time_end: float
    response_time: float
    status_code: int
    method: str
    url: str
    timestamp: str
    success: bool
    error_message: Optional[str] = None
