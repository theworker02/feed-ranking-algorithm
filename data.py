import json
from datetime import datetime, timedelta

from models import User, Content, InteractionHistory

from models import Session

def build_session(interactions,content_pool):
    interaction_list = list(interactions.values())
    recent_categories = []
    for content in content_pool:
        if content.id in interactions:
            recent_categories.append(content.category)
    
    
    return Session(
        start_time=datetime.utcnow(),
        interactions=interaction_list,
        recent_categories=recent_categories
    )



user = User(

    id=1,

    interests={"tech": 0.9, "gaming": 0.7, "news": 0.2},

    follows={101},

    session_minutes=12

)



content_pool = [

    Content(1, 101, "tech", "video", datetime.utcnow() - timedelta(hours=2), 0.8),

    Content(2, 102, "news", "text", datetime.utcnow() - timedelta(days=1), 0.5),

    Content(3, 103, "gaming", "video", datetime.utcnow() - timedelta(hours=6), 0.9),

]


from models import InteractionHistory



def load_interactions(path="events.json"):

    with open(path, "r") as f:

        raw_events = json.load(f)



    interactions = {}



    for event in raw_events:

        interactions[event["content_id"]] = InteractionHistory(

            watched_seconds=event["watched_seconds"],

            content_length=event["content_length"],

            liked=event["liked"],

            commented=event["commented"],

            shared=event["shared"],

            saved=event["saved"],

            skipped_fast=event["skipped_fast"],

        )



    return interactions

