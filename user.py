from dataclasses import dataclass
from datetime import datetime
from typing import List, Optional

@dataclass
class User:
    id: int
    role: str = "user"
    last_request: Optional[datetime] = None
    request_count: int = 0
    context_capacity: int = 0
    context: List[str] = None