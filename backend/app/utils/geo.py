from typing import Tuple
from fastapi import HTTPException

def parse_bbox(bbox: str) -> Tuple[float, float, float, float]:
    parts = [p.strip() for p in bbox.split(",")]
    if len(parts) != 4:
        raise HTTPException(status_code=400, detail="bbox must be minLon,minLat,maxLon,maxLat")
    try:
        minx, miny, maxx, maxy = map(float, parts)
    except ValueError:
        raise HTTPException(status_code=400, detail="bbox values must be numeric")
    if not (-180 <= minx <= 180 and -180 <= maxx <= 180):
        raise HTTPException(status_code=400, detail="bbox longitude must be between -180 and 180")
    if not (-90 <= miny <= 90 and -90 <= maxy <= 90):
        raise HTTPException(status_code=400, detail="bbox latitude must be between -90 and 90")
    if minx >= maxx or miny >= maxy:
        raise HTTPException(status_code=400, detail="bbox min values must be less than max values")
    return minx, miny, maxx, maxy
