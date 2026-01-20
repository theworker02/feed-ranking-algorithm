from dataclasses import dataclass

from datetime import datetime

from typing import List

@dataclass
class Session:
    start_time: datetime
    interactions: List[InteractionHistory]
    recent_categories: List[str]



@dataclass

class User:

    id: int

    interests: dict

    follows: set

    session_minutes: int



@dataclass

class Content:

    id: int

    creator_id: int

    category: str

    media_type: str

    created_at: datetime

    global_engagement: float



@dataclass

class InteractionHistory:

    watched_seconds: float

    content_length: float

    liked: bool

    commented: bool

    shared: bool

    saved: bool

    skipped_fast: bool

