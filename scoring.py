import math

from datetime import datetime



def engagement_score(h):

    score = 0.0

    watch_ratio = h.watched_seconds / max(h.content_length, 1)

    score += watch_ratio * 4



    if h.liked:

        score += 2

    if h.commented:

        score += 3

    if h.shared:

        score += 4

    if h.saved:

        score += 5

    if h.skipped_fast:

        score -= 6



    return score





def relevance_score(user, content):

    interest = user.interests.get(content.category, 0.1)

    follow_bonus = 1.5 if content.creator_id in user.follows else 1.0

    return interest * follow_bonus





def freshness_score(content):

    hours_old = (datetime.utcnow() - content.created_at).total_seconds() / 3600

    return math.exp(-hours_old / 48)





def media_bias(media_type):

    return {"video": 1.4, "image": 1.1}.get(media_type, 1.0)


def topic_rotation_modifier(content, session):

    if not session.recent_categories:

        return 1.0



    recent = session.recent_categories[-5:]  # look at last 5 items

    count = recent.count(content.category)



    if count >= 3:

        return 0.7   # heavy repetition → suppress

    if count == 2:

        return 0.85  # mild repetition

    return 1.0




def rank_score(user, content, history, session):

    score = 0

    score += engagement_score(history) * 0.45

    score += relevance_score(user, content) * 0.30

    score += freshness_score(content) * 0.15

    score += content.global_engagement * 0.10

    score *= media_bias(content.media_type)

    score *= session_fatigue_modifier(session)
    
    score *= topic_rotation_modifier(content, session)

    return score



def session_engagement_rate(session):

    if not session.interactions:

        return 0.0

    engaged = 0

    for i in session.interactions:

        if i.liked or i.commented or i.shared or i.saved:

            engaged += 1



    return engaged / len(session.interactions)

def session_skip_rate(session):

    if not session.interactions:

        return 0.0

    skips = sum(1 for i in session.interactions if i.skipped_fast)

    return skips / len(session.interactions)

def session_fatigue_modifier(session):

    engagement = session_engagement_rate(session)

    skips = session_skip_rate(session)



   
    # Fatigue logic

    if skips > 0.6:

        return 0.7     # suppress feed intensity

    if engagement > 0.5:

        return 1.1     # boost high-interest content

    return 1.0


