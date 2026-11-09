from patients.models import Intake, TinnitusProfile
from rest_framework.response import Response


def normalize(score, max_score):
    return round((score / max_score) * 100)


def create_tinnitus_profile(intake, tq_data):
    if not intake:
        intake = Intake.objects.order_by("-id").first()

    if not intake:
        return Response({"error": "Geen intake gevonden"}, status=400)

    return TinnitusProfile.objects.create(
        intake=intake,
        emotions=normalize(tq_data["factor1_score"], 20),
        participation=normalize(tq_data["factor2_score"], 14),
        cognition=normalize(tq_data["factor3_score"], 16),
        somatic=normalize(tq_data["factor4_score"], 8),
        sleep=normalize(tq_data["factor5_score"], 12),
        hyperacusis=normalize(tq_data["factor6_score"], 10),
        selection=normalize(tq_data["factor7_score"], 10),
    )


def determine_tinnitus_factors(profile):
    factors = []
    mapping = {
        "cognition": "Cognities",
        "participation": "Participatie",
        "emotions": "Emoties",
        "somatic": "Somatisch",
        "sleep": "Slapen",
        "hyperacusis": "Hyperacusis",
        "selection": "Selectie",
    }

    for key, label in mapping.items():
        score = getattr(profile, key)
        if score >= 50:
            factors.append({"label": label, "score": score})

    factors.sort(key=lambda factor: factor["score"], reverse=True)
    return factors


def generate_tinnitus_summary(profile):

    factors = determine_tinnitus_factors(
        profile
    )

    return [
        factor["label"]
        for factor in factors[:3]
    ]



    