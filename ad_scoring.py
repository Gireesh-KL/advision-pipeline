# ad_scoring.py
def score(ad):
    """
    Very simple scoring:
      - base score 0
      - +10 if 'clicks' > 100
      - +5 if 'impressions' > 1000
      - multiply by ctr if present
    """
    clicks = ad.get('clicks', 0)
    impressions = ad.get('impressions', 0)
    ctr = ad.get('ctr', None)

    score = 0
    if clicks > 100:
        score += 10
    if impressions > 1000:
        score += 5

    if ctr:
        try:
            score = score * float(ctr)
        except Exception:
            pass

    return score

def score_batch(payload):
    # payload expected to be a list of ad dicts
    return [score(x) for x in payload]
