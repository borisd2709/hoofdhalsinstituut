from patients.models import Intake, TinnitusProfile


# =====================================================
# NORMALISATIE
# =====================================================

def normalize(score, max_score):
    """
    Zet een ruwe vragenlijstscore om naar 0-100.

    De maximale scores moeten overeenkomen met
    de gebruikte versie van de vragenlijst.
    """

    if max_score <= 0:
        return 0

    score = max(0, min(float(score), max_score))

    return round((score / max_score) * 100)


# =====================================================
# TINNITUSPROFIEL AANMAKEN
# =====================================================

def create_tinnitus_profile(intake, tq_data):

    if not intake:
        intake = Intake.objects.order_by("-id").first()

    if not intake:
        raise ValueError("Geen intake gevonden")

    return TinnitusProfile.objects.create(

        intake=intake,

        emotions=normalize(
            tq_data["factor1_score"], 20
        ),

        participation=normalize(
            tq_data["factor2_score"], 14
        ),

        cognition=normalize(
            tq_data["factor3_score"], 16
        ),

        somatic=normalize(
            tq_data["factor4_score"], 8
        ),

        sleep=normalize(
            tq_data["factor5_score"], 12
        ),

        hyperacusis=normalize(
            tq_data["factor6_score"], 10
        ),

        selection=normalize(
            tq_data["factor7_score"], 10
        ),
    )


# =====================================================
# DOMEINEN
# =====================================================

DOMAIN_LABELS = {

    "cognition": "Cognities",

    "emotions": "Emoties",

    "selection": "Selectie",

    "participation": "Participatie",

    "somatic": "Somatische beïnvloeding",

    "sleep": "Slapen",

    "hyperacusis": "Hyperacusis",

}


# =====================================================
# UITLEG PER DOMEIN
# =====================================================

DOMAIN_EXPLANATIONS = {

    "cognition": (
        "Tinnitus lijkt invloed te hebben op "
        "gedachten, concentratie en de betekenis "
        "die aan klachten wordt gegeven."
    ),

    "emotions": (
        "Tinnitus lijkt emotioneel belastend te zijn. "
        "Het kan belangrijk zijn eerst aandacht "
        "te besteden aan ondersteuning en het "
        "reguleren van spanning."
    ),

    "selection": (
        "Er lijken moeilijkheden aanwezig bij het "
        "selecteren en filteren van prikkels. "
        "Aandachtstraining kan een relevant "
        "onderwerp zijn om verder te onderzoeken."
    ),

    "participation": (
        "Tinnitus lijkt invloed te hebben op "
        "dagelijkse activiteiten, sociale deelname "
        "en het uitvoeren van betekenisvolle bezigheden."
    ),

    "somatic": (
        "Lichamelijke klachten verdienen aandacht. "
        "Binnen een partnerpraktijk kan worden "
        "onderzocht of kaak-, nek- of andere "
        "lichamelijke factoren een rol spelen."
    ),

    "sleep": (
        "Tinnitus lijkt invloed te hebben op "
        "de slaap. Aandacht voor slaapgewoonten "
        "en herstel kan daarom zinvol zijn."
    ),

    "hyperacusis": (
        "Er zijn aanwijzingen voor verhoogde "
        "geluidsgevoeligheid. Het is belangrijk "
        "om te onderzoeken welke geluiden hinder "
        "veroorzaken en hoe dit het dagelijks "
        "functioneren beïnvloedt."
    ),

}


# =====================================================
# BELANGRIJKSTE UITDAGINGEN
# =====================================================

def determine_tinnitus_factors(profile):
    """
    Geeft de drie hoogst scorende domeinen terug.

    Dit zijn relatieve aandachtspunten en geen
    medische diagnoses.
    """

    factors = []

    for key, label in DOMAIN_LABELS.items():

        score = getattr(profile, key, 0)

        factors.append({

            "key": key,

            "label": label,

            "score": score,

            "explanation": DOMAIN_EXPLANATIONS[key],

        })

    factors.sort(
        key=lambda factor: factor["score"],
        reverse=True
    )

    return factors[:3]


# =====================================================
# PERSOONLIJKE SAMENVATTING
# =====================================================

def generate_tinnitus_summary(profile):
    """
    Genereert een persoonlijke samenvatting
    op basis van de belangrijkste domeinen.
    """

    factors = determine_tinnitus_factors(profile)

    if not factors:
        return (
            "Er zijn nog onvoldoende gegevens "
            "voor een persoonlijke samenvatting."
        )

    first = factors[0]["label"]
    second = factors[1]["label"]
    third = factors[2]["label"]

    summary = (
        f"Op basis van jouw antwoorden komen "
        f"{first.lower()} en {second.lower()} "
        f"relatief sterk naar voren. "
        f"Daarnaast verdient {third.lower()} aandacht."
    )

    if profile.emotions >= 70:

        summary += (
            " De emotionele belasting lijkt verhoogd. "
            "Het kan verstandig zijn om eerst aandacht "
            "te besteden aan rust, ondersteuning en "
            "het omgaan met emoties."
        )

    if profile.participation >= 70:

        summary += (
            " Tinnitus lijkt bovendien invloed te hebben "
            "op dagelijkse activiteiten. Het behouden "
            "of geleidelijk hervatten van betekenisvolle "
            "activiteiten verdient aandacht."
        )

    if profile.selection >= 70:

        summary += (
            " Ook aandacht en prikkelfiltering lijken "
            "relevante onderwerpen voor verdere begeleiding."
        )

    if profile.hyperacusis >= 70:

        summary += (
            " De verhoogde geluidsgevoeligheid vraagt "
            "om een zorgvuldige beoordeling voordat "
            "geluidsoefeningen worden ingezet."
        )

    return summary


# =====================================================
# BETEKENIS VOOR BEGELEIDING
# =====================================================

def generate_tinnitus_guidance(profile):
    """
    Geeft mogelijke aandachtspunten voor begeleiding.

    De grens van 70 is voorlopig een ontwerpkeuze,
    geen gevalideerde klinische afkapwaarde.
    """

    guidance = []

    if profile.emotions >= 70:

        guidance.append({
            "domain": "Emoties",
            "advice": (
                "Besteed aandacht aan emotionele "
                "belasting en de behoefte aan ondersteuning."
            ),
            "module": "Module 2",
        })

    if profile.cognition >= 70:

        guidance.append({
            "domain": "Cognities",
            "advice": (
                "Onderzoek gedachten, verwachtingen "
                "en de betekenis die tinnitus krijgt."
            ),
            "module": "Module 2 en 3",
        })

    if profile.selection >= 70:

        guidance.append({
            "domain": "Selectie",
            "advice": (
                "Onderzoek aandacht, prikkelverwerking "
                "en mogelijkheden voor aandachtstraining."
            ),
            "module": "Module 3",
        })

    if profile.participation >= 70:

        guidance.append({
            "domain": "Participatie",
            "advice": (
                "Onderzoek welke betekenisvolle activiteiten "
                "worden beperkt of vermeden."
            ),
            "module": "Module 4 en 6",
        })

    if profile.somatic >= 70:

        guidance.append({
            "domain": "Somatische beïnvloeding",
            "advice": (
                "Overweeg een aanvullende lichamelijke "
                "beoordeling binnen de partnerpraktijk."
            ),
            "module": "Module 5 - Verdieping",
        })

    if profile.sleep >= 70:

        guidance.append({
            "domain": "Slapen",
            "advice": (
                "Besteed aandacht aan slaapgewoonten "
                "en herstelvoorwaarden."
            ),
            "module": "Module 5",
        })

    if profile.hyperacusis >= 70:

        guidance.append({
            "domain": "Hyperacusis",
            "advice": (
                "Onderzoek de aard van de geluidsgevoeligheid "
                "en stem eventuele geluidsoefeningen "
                "zorgvuldig af."
            ),
            "module": "Individuele begeleiding",
        })

    return guidance