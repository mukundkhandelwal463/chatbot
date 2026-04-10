import re

# ---------------- SERVICE KEYWORDS ----------------
SERVICES = {
    "plumbing": [
        "plumber","plumbing","pipe","leak","leaking","water leak","tap","faucet","drain",
        "blocked drain","toilet","flush","washroom issue","bathroom pipe","water problem",
        "pipeline","sewage","tank","motor not working","geyser leak",
        "plumber chahiye","pipe leak","paani leak","nal kharab","toilet jam","drain jam",
        "motor kharab","paani ka issue","pipeline problem"
    ],

    "cleaning":[
        "cleaning","clean","deep cleaning","house cleaning","kitchen cleaning","bathroom cleaning",
        "sofa cleaning","dusting","mopping","sanitize","sanitization","maid","house help",
        "floor cleaning","window cleaning","safai","ghar ki safai","deep safai",
        "kitchen saaf","pocha","jhaadu","maid chahiye"
    ],

    "electrician":[
        "electrician","light not working","switch problem","wiring issue","fan not working",
        "ac not working","power issue","short circuit","socket problem","electric board",
        "bijli problem","light kharab","switch kharab","fan nahi chal raha","short circuit",
        "wiring issue"
    ],

    "cooking":[
        "cook","cooking","chef","meal preparation","food cook","kitchen help","home cook",
        "cook chahiye","khana banana","rasoi help","ghar ka khana"
    ]
}

# ---------------- URGENCY ----------------
HIGH = ["urgent","immediately","asap","right now","jaldi","turant","abhi","emergency","fast","quick"]
MEDIUM = ["today","aaj","within 1 hour","soon","thodi der"]
LOW = ["tomorrow","kal","next week","later","schedule"]

# ---------------- LOCATION ----------------
LOCATION_WORDS = ["near me","nearby","ghar","home","flat","society","apartment"]

# ---------------- NON BOOKING ----------------
BLOCKED = ["who is","what is","define","weather","news","joke","calculate","virat kohli"]

# ------------------------------------------------

def contains_any(text, keywords):
    for word in keywords:
        if word in text:
            return True
    return False


def detect_service(text):
    scores = {}

    for service, words in SERVICES.items():
        score = sum(1 for w in words if w in text)
        if score > 0:
            scores[service] = score

    if not scores:
        return None

    # choose best matched service
    return max(scores, key=scores.get)


def detect_urgency(text):
    if contains_any(text, HIGH):
        return "high"
    if contains_any(text, MEDIUM):
        return "medium"
    if contains_any(text, LOW):
        return "low"
    return "medium"


def detect_location(text):
    return "mentioned" if contains_any(text, LOCATION_WORDS) else "current"


# ---------------- MAIN FUNCTION ----------------
def extract_booking(user_message):

    text = user_message.lower()

    # reject general questions
    if contains_any(text, BLOCKED):
        return {"error": "Only booking services supported"}

    service = detect_service(text)

    if not service:
        return {"error": "Only booking services supported"}

    return {
        "service": service,
        "urgency": detect_urgency(text),
        "time_preference": "now",
        "location": detect_location(text),
        "confidence": 0.96
    }
