
import re
from review_words import pos, neg


def analyze_review(rv):

    # Convert review to lowercase words.
    # This also removes punctuation around words.
    wd = re.findall(r"[a-zA-Z]+", rv.lower())

    pw = []
    nw = []
    ar = []

    # Count every positive and negative word.
    ps = 0
    ns = 0

    for w in wd:

        if w in pos:
            ps += 1

            # Keep the displayed word only once.
            if w not in pw:
                pw.append(w)

        if w in neg:
            ns += 1

            # Keep the displayed word only once.
            if w not in nw:
                nw.append(w)

    # Identify review areas.
    for w in wd:

        if w in ["service", "support", "response", "complaint"]:
            if "service" not in ar:
                ar.append("service")

        elif w in ["product", "quality", "damaged", "broken", "defective"]:
            if "product" not in ar:
                ar.append("product")

        elif w in ["delivery", "late", "delayed", "shipping"]:
            if "delivery" not in ar:
                ar.append("delivery")

        elif w in ["price", "expensive", "costly", "affordable"]:
            if "price" not in ar:
                ar.append("price")

        elif w in ["app", "application", "website", "error"]:
            if "app" not in ar:
                ar.append("app")

        elif w in ["staff", "employee", "employees", "worker"]:
            if "staff" not in ar:
                ar.append("staff")

    # Decide the final result using total word counts.
    if ps > ns:
        rs = "Positive"

    elif ns > ps:
        rs = "Negative"

    elif ps > 0 and ns > 0:
        rs = "Mixed"

    else:
        rs = "Neutral"

    return rs, pw, nw, ar
