from scoring import rank_score

from data import user, content_pool, load_interactions, build_session
interaction_map = load_interactions()
session = build_session(interaction_map, content_pool)



def generate_feed(user, content_pool, Interaction_map, session):

    ranked = []



    for content in content_pool:

        history = Interaction_map.get(content.id)

        if not history:

            continue



        score = rank_score(user, content, history, session)

        ranked.append((score, content))



    ranked.sort(key=lambda x: x[0], reverse=True)

    return ranked







