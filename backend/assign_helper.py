from helpers_data import helpers
import random

def assign_helper(service):

    # Step 1: filter helpers
    available = [h for h in helpers if h["skill"] == service and h["available"]]

    if not available:
        return None

    # Step 2: sort by nearest + best rating
    available.sort(key=lambda x: (x["distance"], -x["rating"]))

    # Step 3: try assigning helpers one by one
    for helper in available:

        # simulate helper accept/reject (for demo realism)
        accepted = random.choice([True, True, True, False])  # 75% accept

        if accepted:
            helper["available"] = False

            eta = int(helper["distance"] * 6 + 3)

            return {
                "helper_name": helper["name"],
                "rating": helper["rating"],
                "eta_minutes": eta,
                "status": "assigned"
            }

        # if rejected → try next helper automatically
        print(f"{helper['name']} rejected → reassigning...")

    # If all rejected
    return {"status": "all_helpers_rejected"}
