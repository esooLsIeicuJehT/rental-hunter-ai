"""Transparent preference scoring. Scores are prioritization aids, not guarantees."""
from typing import Any

WEIGHTS = {
    "bedrooms": 20,
    "rent": 25,
    "pets": 20,
    "yard": 15,
    "location": 10,
    "amenities": 10,
}


def score_listing(listing: dict[str, Any], preferences: dict[str, Any]) -> dict[str, Any]:
    """Return a 0-100 match score and explicit reasons.

    Missing data is neutral (not treated as a match); uncertain pet policies are
    flagged for human confirmation and never assumed to allow the household.
    """
    points = 0
    possible = 0
    reasons: list[str] = []
    bedrooms = listing.get("bedrooms")
    target_beds = preferences.get("bedrooms", [2, 3])
    possible += WEIGHTS["bedrooms"]
    if isinstance(bedrooms, (int, float)) and target_beds[0] <= bedrooms <= target_beds[1]:
        points += WEIGHTS["bedrooms"]
        reasons.append("Bedroom count matches")
    elif bedrooms is not None:
        reasons.append("Bedroom count outside preference")

    rent = listing.get("rent")
    max_rent = preferences.get("max_rent")
    if max_rent:
        possible += WEIGHTS["rent"]
        if isinstance(rent, (int, float)) and rent <= max_rent:
            points += WEIGHTS["rent"]
            reasons.append("Asking rent is within budget")
        elif rent is not None:
            reasons.append("Asking rent exceeds budget")
    else:
        reasons.append("Budget not configured")

    pet_status = str(listing.get("pet_policy", "unknown")).lower()
    possible += WEIGHTS["pets"]
    if pet_status == "allows_required_pets":
        points += WEIGHTS["pets"]
        reasons.append("Pet policy marked as compatible; verify directly")
    elif pet_status in {"considered", "unknown", "case_by_case"}:
        points += WEIGHTS["pets"] * 0.25
        reasons.append("Pet acceptance needs direct confirmation")
    else:
        reasons.append("Pet policy may not fit")

    if preferences.get("prefer_fenced_yard"):
        possible += WEIGHTS["yard"]
        if listing.get("fenced_yard") is True:
            points += WEIGHTS["yard"]
            reasons.append("Fenced yard listed")
        elif listing.get("fenced_yard") is None:
            reasons.append("Yard details unavailable")
    if preferences.get("locations"):
        possible += WEIGHTS["location"]
        if listing.get("location") in preferences["locations"]:
            points += WEIGHTS["location"]
            reasons.append("Location is in search area")
    if preferences.get("amenity_preferences"):
        possible += WEIGHTS["amenities"]
        found = set(listing.get("amenities", []))
        wanted = set(preferences["amenity_preferences"])
        if wanted:
            points += WEIGHTS["amenities"] * len(found & wanted) / len(wanted)
            reasons.append(f"{len(found & wanted)} of {len(wanted)} preferred amenity tags found")

    score = round((points / possible) * 100) if possible else 0
    return {"score": score, "reasons": reasons, "needs_pet_confirmation": pet_status != "allows_required_pets"}
