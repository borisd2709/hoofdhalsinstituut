def calculate_profile(intake):

    jaw_score = 0
    neck_score = 0

    # kaak

    if intake.tinnitus_changes_jaw:
        jaw_score += 40

    if intake.clenching >= 3:
        jaw_score += 20

    if intake.grinding >= 3:
        jaw_score += 15

    # nek

    if intake.tinnitus_changes_neck:
        neck_score += 40

    if intake.neck_pain >= 5:
        neck_score += 30

    if intake.neck_pain >= 8:
        neck_score += 20

    # stress

    stress_score = intake.stress_score * 10

    # slaap

    sleep_score = max(
        0,
        100 - (intake.sleep_quality * 10)
    )

    somatosensory_score = min(
        100,
        jaw_score + neck_score
    )

    scores = {
        "jaw_score": min(jaw_score, 100),
        "neck_score": min(neck_score, 100),
        "stress_score": min(stress_score, 100),
        "sleep_score": min(sleep_score, 100),
        "somatosensory_score": somatosensory_score,
    }

    scores["top_factors"] = determine_factors(scores)
    return scores


def determine_factors(scores):

    factors = []

    mapping = {
        "jaw_score": "Kaakbelasting",
        "neck_score": "Nekbelasting",
        "stress_score": "Stress & spierspanning",
        "sleep_score": "Slaap en herstel",
    }

    for key, label in mapping.items():

        score = scores.get(key, 0)

        if score >= 50:

            factors.append({
                "key": key,
                "label": label,
                "score": score
            })

    factors.sort(
        key=lambda item: item["score"],
        reverse=True
    )

    return factors


def create_summary(scores):

    summary = []

    if scores["jaw_score"] >= 70:
        summary.append(
            "Sterke aanwijzingen voor kaakgerelateerde belasting"
        )

    if scores["neck_score"] >= 70:
        summary.append(
            "Nekfactoren lijken een belangrijke rol te spelen"
        )

    if scores["stress_score"] >= 70:
        summary.append(
            "Stress en spierspanning lijken relevant"
        )

    return summary


def explain_profile(intake):

    explanations = []

    if intake.tinnitus_changes_jaw:
        explanations.append(
            "Tinnitus verandert bij kaakbeweging"
        )

    if intake.tinnitus_changes_neck:
        explanations.append(
            "Tinnitus verandert bij nekbeweging"
        )

    if intake.clenching >= 3:
        explanations.append(
            "Regelmatig klemgedrag"
        )

    if intake.grinding >= 3:
        explanations.append(
            "Regelmatig knarsen"
        )

    if intake.neck_pain >= 5:
        explanations.append(
            "Nekklachten aanwezig"
        )

    if intake.stress_score >= 7:
        explanations.append(
            "Verhoogde stressbelasting"
        )

    if intake.sleep_quality <= 5:
        explanations.append(
            "Verminderde slaapkwaliteit"
        )

    return explanations

def generate_conclusions(scores):

    conclusions = []

    if scores["jaw_score"] >= 70:
        conclusions.append({
            "title": "Kaakbelasting",
            "score": scores["jaw_score"],
            "text": (
                "Uw antwoorden wijzen op sterke aanwijzingen "
                "voor een mogelijke relatie tussen "
                "kaakbelasting en uw klachten."
            ),
        })

    elif scores["jaw_score"] >= 50:
        conclusions.append({
            "title": "Kaakbelasting",
            "score": scores["jaw_score"],
            "text": (
                "Uw antwoorden wijzen op een mogelijke relatie "
                "tussen kaakbelasting en uw klachten."
            ),
        })

    if scores["neck_score"] >= 70:
        conclusions.append({
            "title": "Nekbelasting",
            "score": scores["neck_score"],
            "text": (
                "Nekfactoren lijken sterk aanwezig en kunnen "
                "mogelijk bijdragen aan uw klachten."
            ),
        })

    elif scores["neck_score"] >= 50:
        conclusions.append({
            "title": "Nekbelasting",
            "score": scores["neck_score"],
            "text": (
                "Nekfactoren lijken een rol te spelen bij "
                "uw klachten."
            ),
        })

    if scores["stress_score"] >= 70:
        conclusions.append({
            "title": "Stress & spierspanning",
            "score": scores["stress_score"],
            "text": (
                "Stress en verhoogde spierspanning lijken "
                "belangrijke beïnvloedende factoren."
            ),
        })

    if scores["sleep_score"] >= 70:
        conclusions.append({
            "title": "Slaapbelasting",
            "score": scores["sleep_score"],
            "text": (
                "Een verminderde slaapkwaliteit lijkt een "
                "relevante factor te zijn."
            ),
        })

    return conclusions

def recommend_next_steps(scores):

    recommendations = []

    if scores["jaw_score"] >= 50:
        recommendations.append({
            "title": "Kaak en tinnitus",
            "slug": "kaak-en-tinnitus",
        })

    if scores["neck_score"] >= 50:
        recommendations.append({
            "title": "Nekbelasting",
            "slug": "nekbelasting",
        })

    if scores["stress_score"] >= 50:
        recommendations.append({
            "title": "Stress en spierspanning",
            "slug": "stress-en-spierspanning",
        })

    if scores["sleep_score"] >= 50:
        recommendations.append({
            "title": "Slaap en herstel",
            "slug": "slaap-en-herstel",
        })

    return recommendations

def recommend_next_steps(scores):

    recommendations = []

    if scores["jaw_score"] >= 50:

        recommendations.append({
            "title": "Kaak en tinnitus",
            "slug": "kaak-en-tinnitus",
            "description":
                "Leer hoe kaakbelasting mogelijk invloed heeft op tinnitus."
        })

        recommendations.append({
            "title": "Klemgedrag",
            "slug": "klemgedrag",
            "description":
                "Ontdek hoe klemmen en knarsen uw klachten kunnen beïnvloeden."
        })

    if scores["neck_score"] >= 50:

        recommendations.append({
            "title": "Nekbelasting",
            "slug": "nekbelasting",
            "description":
                "Inzicht in de invloed van nekspanning en houding."
        })

    if scores["stress_score"] >= 50:

        recommendations.append({
            "title": "Stress en spierspanning",
            "slug": "stress-en-spierspanning",
            "description":
                "Leer hoe spanning invloed kan hebben op klachten."
        })

    return recommendations

