import math

def summarize_track(points, fps):
    if len(points)<2:return None
    first,last=points[0],points[-1];dt=max((last['frame']-first['frame'])/fps,1e-6)
    dx=last['x']-first['x'];dy=last['y']-first['y']
    return {'vx':dx/dt,'vy':dy/dt,'speed_px_s':math.hypot(dx,dy)/dt,'direction':math.degrees(math.atan2(dy,dx))}

def closest_approach(a,b):
    # Compare synchronised image-space samples; pixel distance is not physical distance.
    by_frame={p['frame']:p for p in b};pairs=[(math.hypot(p['x']-by_frame[p['frame']]['x'],p['y']-by_frame[p['frame']]['y']),p['frame']) for p in a if p['frame'] in by_frame]
    return min(pairs) if pairs else (None,None)
