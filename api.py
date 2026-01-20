from fastapi import FastAPI

from data import user, content_pool, load_interactions, build_session

from scoring import rank_score



app = FastAPI(title="Feed Ranking API")





@app.get("/feed")

def get_feed():

    interaction_map = load_interactions()

    session = build_session(interaction_map, content_pool)



    ranked = []



    for content in content_pool:

        history = interaction_map.get(content.id)

        if not history:

            continue



        score = rank_score(user, content, history, session)

        ranked.append({

            "content_id": content.id,

            "category": content.category,

            "media_type": content.media_type,

            "score": round(score, 3)

        })



    ranked.sort(key=lambda x: x["score"], reverse=True)

    return ranked

