from typing import Dict


# =====================================================
# HULPFUNCTIES
# =====================================================

def clamp(value, minimum=0, maximum=10):
    """
    Zorgt dat een waarde binnen de toegestane
    grenzen blijft.
    """
    return max(minimum, min(float(value), maximum))


def normalize(value, max_score=10):
    """
    Zet een score om naar een percentage van 0-100.
    """
    return round(
        clamp(value, 0, max_score) / max_score * 100
    )


def get_score(intake, field, default=0):
    """
    Leest een intakeveld en voorkomt fouten
    wanneer een optioneel veld ontbreekt.
    """
    value = getattr(intake, field, default)

    if value is None:
        return default

    return clamp(value)


# =====================================================
# PROFIELBEREKENING
# =====================================================

def calculate_profile(intake):

    return {
        "catastrophizing": calculate_catastrophizing(intake),
        "fear": calculate_fear(intake),
        "hypervigilance": calculate_hypervigilance(intake),
        "avoidance": calculate_avoidance(intake),
        "somatic": calculate_somatic(intake),
        "arousal": calculate_arousal(intake),
        "actualize_readiness": calculate_actualize_readiness(intake),
    }


# =====================================================
# CATASTROFEREN
# =====================================================

def calculate_catastrophizing(intake):
    """
    Voorlopige indicator voor negatieve verwachtingen.

    Let op:
    fear_of_sound is geen volledige gevalideerde
    maat voor catastroferen.
    """

    score = get_score(intake, "fear_of_sound")

    return normalize(score)


# =====================================================
# ANGST
# =====================================================

def calculate_fear(intake):

    fear = get_score(intake, "fear")

    fear_of_sound = get_score(
        intake,
        "fear_of_sound"
    )

    score = (
        fear * 0.70
        + fear_of_sound * 0.30
    )

    return normalize(score)


# =====================================================
# HYPERVIGILANTIE
# =====================================================

def calculate_hypervigilance(intake):

    attention = get_score(
        intake,
        "hypervigilance"
    )

    stress = get_score(
        intake,
        "stress_score"
    )

    fear = get_score(
        intake,
        "fear"
    )

    score = (
        attention * 0.70
        + stress * 0.20
        + fear * 0.10
    )

    return normalize(score)


# =====================================================
# VERMIJDING
# =====================================================

def calculate_avoidance(intake):

    avoidance = get_score(
        intake,
        "avoidance"
    )

    participation = get_score(
        intake,
        "activity_restriction"
    )

    score = (
        avoidance * 0.70
        + participation * 0.30
    )

    return normalize(score)


# =====================================================
# SOMATISCHE BEINVLOEDING
# =====================================================

def calculate_somatic(intake):

    """
    Somatische score op basis van:

    - Klemmen
    - Knarsen
    - Nekpijn
    - Kaakmodulatie
    - Nekmodulatie

    Klemmen en knarsen worden gemeten op 0-5.
    De overige numerieke invoer op 0-10.
    """

    clenching = clamp(
        getattr(intake, "clenching", 0),
        0,
        5
    ) * 2

    grinding = clamp(
        getattr(intake, "grinding", 0),
        0,
        5
    ) * 2

    neck_pain = get_score(
        intake,
        "neck_pain"
    )

    jaw_modulation = (
        10 if intake.tinnitus_changes_jaw else 0
    )

    neck_modulation = (
        10 if intake.tinnitus_changes_neck else 0
    )

    score = (
        clenching * 0.20
        + grinding * 0.15
        + neck_pain * 0.25
        + jaw_modulation * 0.20
        + neck_modulation * 0.20
    )

    return normalize(score)


# =====================================================
# AROUSAL / STRESS EN HERSTEL
# =====================================================

def calculate_arousal(intake):

    stress = get_score(
        intake,
        "stress_score"
    )

    sleep_quality = get_score(
        intake,
        "sleep_quality"
    )

    hypervigilance = get_score(
        intake,
        "hypervigilance"
    )

    sleep_problem = 10 - sleep_quality

    score = (
        stress * 0.50
        + sleep_problem * 0.30
        + hypervigilance * 0.20
    )

    return normalize(score)


# =====================================================
# ACTUALIZE READINESS
# =====================================================

def calculate_actualize_readiness(intake):

    self_efficacy = get_score(
        intake,
        "self_efficacy"
    )

    value_direction = get_score(
        intake,
        "value_direction"
    )

    score = (
        self_efficacy * 0.50
        + value_direction * 0.50
    )

    return normalize(score)


# =====================================================
# LABELS
# =====================================================

PROFILE_LABELS = {
    "catastrophizing": "Catastroferen",
    "fear": "Angst",
    "hypervigilance": "Hypervigilantie",
    "avoidance": "Vermijding",
    "somatic": "Somatische beïnvloeding",
    "arousal": "Stress & Herstel",
    "actualize_readiness": "Actualize Readiness",
}


# =====================================================
# BELANGRIJKSTE FACTOREN
# =====================================================

def determine_factors(profile: Dict):
    """
    Geeft altijd de drie hoogste belastingsscores.

    Actualize Readiness wordt uitgesloten,
    omdat een hoge score daar positief is.
    """

    burden_scores = {
        key: value
        for key, value in profile.items()
        if key != "actualize_readiness"
    }

    ranked = sorted(
        burden_scores.items(),
        key=lambda item: item[1],
        reverse=True
    )

    return [
        {
            "key": key,
            "label": PROFILE_LABELS[key],
            "score": score,
        }
        for key, score in ranked[:3]
    ]


# =====================================================
# UITLEG PROFIEL
# =====================================================

def explain_profile(profile: Dict):

    explanations = []

    if profile["catastrophizing"] >= 60:
        explanations.append(
            "Er zijn aanwijzingen voor zorgen over "
            "mogelijke negatieve gevolgen van geluid."
        )

    if profile["fear"] >= 60:
        explanations.append(
            "Angst voor verergering van klachten "
            "lijkt aandacht te verdienen."
        )

    if profile["hypervigilance"] >= 60:
        explanations.append(
            "Uw aandacht lijkt regelmatig gericht "
            "op tinnitus en lichamelijke signalen."
        )

    if profile["avoidance"] >= 60:
        explanations.append(
            "Uw klachten lijken invloed te hebben "
            "op activiteiten die u uitvoert of vermijdt."
        )

    if profile["somatic"] >= 60:
        explanations.append(
            "Kaak- en nekfactoren verdienen aandacht "
            "bij verdere beoordeling."
        )

    if profile["arousal"] >= 60:
        explanations.append(
            "Stress, alertheid en herstel lijken "
            "belangrijke aandachtspunten."
        )

    if profile["actualize_readiness"] < 40:
        explanations.append(
            "Het kan zinvol zijn eerst te werken aan "
            "vertrouwen in eigen kunnen en persoonlijke richting."
        )

    if not explanations:
        explanations.append(
            "Er komen op basis van deze intake geen "
            "duidelijk verhoogde belastingsscores naar voren."
        )

    return explanations


# =====================================================
# PERSOONLIJKE SAMENVATTING
# =====================================================

def generate_conclusions(profile: Dict):

    top_factors = determine_factors(profile)

    first = top_factors[0]["label"]
    second = top_factors[1]["label"]
    third = top_factors[2]["label"]

    summary = (
        f"Op basis van uw intake komen {first.lower()} "
        f"en {second.lower()} relatief sterk naar voren. "
        f"Daarnaast verdient {third.lower()} aandacht. "
    )

    readiness = profile["actualize_readiness"]

    if readiness < 40:
        summary += (
            "Uw antwoorden wijzen erop dat ondersteuning "
            "bij zelfvertrouwen, herstel en persoonlijke "
            "richting waardevol kan zijn."
        )

    elif readiness < 70:
        summary += (
            "Er lijken aanknopingspunten aanwezig om "
            "verder te werken aan zelfsturing en "
            "persoonlijke ontwikkeling."
        )

    else:
        summary += (
            "Uw antwoorden wijzen op relatief veel "
            "vertrouwen in eigen kunnen en een "
            "duidelijke persoonlijke richting."
        )

    return summary


# =====================================================
# PERSOONLIJK ADVIES
# =====================================================

def recommend_next_steps(profile: Dict):

    recommendations = []

    if profile["catastrophizing"] >= 60:
        recommendations.append(
            "Module 2 - Stress, angst en tinnitus"
        )

    if profile["fear"] >= 60:
        recommendations.append(
            "Module 2 - Angst en hypervigilantie"
        )

    if profile["hypervigilance"] >= 60:
        recommendations.extend([
            "Module 2 - Hypervigilantie",
            "Module 3 - Aandacht en neuroplasticiteit",
        ])

    if profile["avoidance"] >= 60:
        recommendations.extend([
            "Module 3 - Geluidsexposure",
            "Module 6 - Van vermijden naar leven",
        ])

    if profile["somatic"] >= 60:
        recommendations.extend([
            "Module 2 - Kaak, nek en tinnitus",
            "Module 5 - Verdieping asymmetrie",
        ])

    if profile["arousal"] >= 60:
        recommendations.extend([
            "Module 3 - Ademhaling en bodyscan",
            "Module 5 - Slapen en herstel",
        ])

    if profile["actualize_readiness"] >= 60:
        recommendations.append(
            "Module 6 - Mijn kompas en waarden"
        )

    if not recommendations:
        recommendations.append(
            "Start met Module 1 - Begrijpen van tinnitus"
        )

    # Dubbele aanbevelingen verwijderen
    return list(dict.fromkeys(recommendations))