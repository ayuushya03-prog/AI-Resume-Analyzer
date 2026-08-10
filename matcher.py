def match_skills(candidate, job):
    matched = list(set(candidate) & set(job))
    missing = list(set(job) - set(candidate))

    if len(job) == 0:
        score = 0
    else:
        score = (len(matched) / len(job)) * 100

    return round(score, 2), matched, missing 