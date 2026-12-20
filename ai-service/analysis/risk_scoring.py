def score_conflict(ttc=None, pet=None, closest_approach=None, evasive=False, confidence=0.0, trajectory_intersection=False):
    """Transparent heuristic score (0-100), not a collision probability."""
    score=0; reasons=[]
    if ttc is not None and 0 < ttc <= 1.5: score+=35; reasons.append(f"short estimated TTC ({ttc:.2f}s)")
    elif ttc is not None and ttc <= 3: score+=20; reasons.append(f"reduced estimated TTC ({ttc:.2f}s)")
    if pet is not None and 0 <= pet <= 0.75: score+=30; reasons.append(f"short PET ({pet:.2f}s)")
    elif pet is not None and pet <= 1.5: score+=15; reasons.append(f"reduced PET ({pet:.2f}s)")
    if trajectory_intersection: score+=15; reasons.append('estimated trajectories intersect')
    if evasive: score+=10; reasons.append('possible sudden evasive movement')
    if closest_approach is not None and closest_approach < 35: score+=10; reasons.append(f"small image-space closest approach ({closest_approach:.1f}px)")
    score=min(100,score); level='HIGH' if score>=70 else 'MEDIUM' if score>=40 else 'LOW' if score>0 else 'UNCERTAIN'
    if confidence < .35: level='UNCERTAIN'; reasons.append('low supporting detection confidence')
    return {'riskScore':score,'riskLevel':level,'explanation':'; '.join(reasons) or 'No sufficiently supported conflict indicators.'}
