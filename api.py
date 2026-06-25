from fastapi import FastAPI
from models import InteractionHistory
from data import user, content_pool, load_interactions, build_session
from scoring import rank_score

app = FastAPI(title="Feed Ranking API")

DEFAULT_HISTORY = InteractionHistory(
    watched_seconds=0.0,
    content_length=1.0,
    liked=False,
    commented=False,
    shared=False,
    saved=False,
    skipped_fast=False,
)


@app.get("/feed")
def get_feed():
    interaction_map = load_interactions()
    session = build_session(interaction_map, content_pool)

    ranked = []

    for content in content_pool:
        history = interaction_map.get(content.id, DEFAULT_HISTORY)
        score = rank_score(user, content, history, session)
        ranked.append({
            "content_id": content.id,
            "category": content.category,
            "media_type": content.media_type,
            "score": round(score, 3)
        })

    ranked.sort(key=lambda x: x["score"], reverse=True)
    return ranked