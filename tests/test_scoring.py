from app.scoring import score_listing

def test_bedroom_budget_and_yard_match():
    result = score_listing(
        {"bedrooms": 3, "rent": 2200, "pet_policy": "allows_required_pets",
         "fenced_yard": True, "location": "Town", "amenities": ["parks"]},
        {"bedrooms": [2, 3], "max_rent": 2500, "locations": ["Town"],
         "prefer_fenced_yard": True, "amenity_preferences": ["parks"]}
    )
    assert result["score"] == 100
    assert result["needs_pet_confirmation"] is False

def test_unknown_pet_policy_is_flagged():
    result = score_listing({"bedrooms": 2, "pet_policy": "unknown"},
                           {"bedrooms": [2, 3]})
    assert result["needs_pet_confirmation"] is True
