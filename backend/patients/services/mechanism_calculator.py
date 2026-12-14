class MechanismCalculator:

    """
    Combineert het intakeprofiel met het
    Tinnitusprofiel.

    De scores zijn indicatieve aandachtspunten.
    Ze zijn geen diagnostische uitkomsten.
    """

    @staticmethod
    def calculate(intake_profile, tinnitus_profile):

        if not intake_profile or not tinnitus_profile:
            return []

        mechanisms = []

        def add_mechanism(
            key,
            name,
            score,
            description,
            evidence,
            exercises,
            modules,
        ):
            mechanisms.append({
                "key": key,
                "name": name,
                "score": round(score),
                "description": description,
                "evidence": evidence,
                "exercises": exercises,
                "modules": modules,
            })

        # =====================================
        # 1. ANGST EN CATASTROFEREN
        # =====================================

        fear_score = (
            intake_profile.fear * 0.40
            + intake_profile.catastrophizing * 0.35
            + tinnitus_profile.emotions * 0.25
        )

        add_mechanism(
            key="fear_catastrophizing",
            name="Angst en catastroferen",
            score=fear_score,
            description=(
                "Angst en negatieve verwachtingen kunnen "
                "ervoor zorgen dat tinnitus als bedreigend "
                "wordt ervaren. Emotionele belasting kan "
                "daarbij een aanvullend aandachtspunt zijn."
            ),
            evidence=[
                {
                    "source": "Intake",
                    "label": "Angst",
                    "score": intake_profile.fear,
                },
                {
                    "source": "Intake",
                    "label": "Catastroferen",
                    "score": intake_profile.catastrophizing,
                },
                {
                    "source": "Tinnitus Questionnaire",
                    "label": "Emoties",
                    "score": tinnitus_profile.emotions,
                },
            ],
            exercises=[
                "Lichaamsbewustzijn",
                "Ademhaling",
                "Gedachten en verwachtingen onderzoeken",
            ],
            modules=[2, 3],
        )

        # =====================================
        # 2. HYPERVIGILANTIE EN SELECTIE
        # =====================================

        attention_score = (
            intake_profile.hypervigilance * 0.45
            + tinnitus_profile.selection * 0.35
            + tinnitus_profile.cognition * 0.20
        )

        add_mechanism(
            key="hypervigilance_selection",
            name="Hypervigilantie en selectie",
            score=attention_score,
            description=(
                "De antwoorden kunnen wijzen op moeite "
                "met het flexibel richten van aandacht. "
                "Tinnitus kan daardoor relatief veel "
                "bewuste aandacht krijgen."
            ),
            evidence=[
                {
                    "source": "Intake",
                    "label": "Hypervigilantie",
                    "score": intake_profile.hypervigilance,
                },
                {
                    "source": "Tinnitus Questionnaire",
                    "label": "Selectie",
                    "score": tinnitus_profile.selection,
                },
                {
                    "source": "Tinnitus Questionnaire",
                    "label": "Cognities",
                    "score": tinnitus_profile.cognition,
                },
            ],
            exercises=[
                "Bodyscan",
                "Geluidsexposure",
                "Aandachtstraining",
            ],
            modules=[2, 3],
        )

        # =====================================
        # 3. VERMIJDING EN PARTICIPATIE
        # =====================================

        avoidance_score = (
            intake_profile.avoidance * 0.55
            + tinnitus_profile.participation * 0.45
        )

        add_mechanism(
            key="avoidance_participation",
            name="Vermijding en participatie",
            score=avoidance_score,
            description=(
                "De antwoorden kunnen erop wijzen dat "
                "tinnitus invloed heeft op dagelijkse "
                "activiteiten. Het is belangrijk om "
                "onderscheid te maken tussen daadwerkelijke "
                "vermijding en beperkingen door andere oorzaken."
            ),
            evidence=[
                {
                    "source": "Intake",
                    "label": "Vermijding",
                    "score": intake_profile.avoidance,
                },
                {
                    "source": "Tinnitus Questionnaire",
                    "label": "Participatie",
                    "score": tinnitus_profile.participation,
                },
            ],
            exercises=[
                "Geleidelijke hervatting van activiteiten",
                "Waardengerichte activiteiten",
                "Gedragsverandering",
            ],
            modules=[4, 6],
        )

        # =====================================
        # 4. SOMATISCHE BEINVLOEDING
        # =====================================

        somatic_score = (
            intake_profile.somatic * 0.65
            + tinnitus_profile.somatic * 0.35
        )

        add_mechanism(
            key="somatic",
            name="Somatische beïnvloeding",
            score=somatic_score,
            description=(
                "Lichamelijke klachten en mogelijke "
                "invloeden vanuit kaak en nek verdienen "
                "aandacht. Aanvullend onderzoek kan helpen "
                "om de betekenis hiervan te beoordelen."
            ),
            evidence=[
                {
                    "source": "Intake",
                    "label": "Somatische beïnvloeding",
                    "score": intake_profile.somatic,
                },
                {
                    "source": "Tinnitus Questionnaire",
                    "label": "Somatisch",
                    "score": tinnitus_profile.somatic,
                },
            ],
            exercises=[
                "Lichaamsbewustzijn",
                "Ademhaling",
                "Kaak- en nekonderzoek",
            ],
            modules=[3, 5],
        )

        # =====================================
        # 5. STRESS EN HERSTEL
        # =====================================

        arousal_score = (
            intake_profile.arousal * 0.50
            + tinnitus_profile.sleep * 0.30
            + tinnitus_profile.emotions * 0.20
        )

        add_mechanism(
            key="stress_recovery",
            name="Stress en herstel",
            score=arousal_score,
            description=(
                "Stress, emotionele belasting en "
                "slaapproblemen kunnen samenhangen "
                "met verhoogde alertheid en minder "
                "ruimte voor herstel."
            ),
            evidence=[
                {
                    "source": "Intake",
                    "label": "Stress & Herstel",
                    "score": intake_profile.arousal,
                },
                {
                    "source": "Tinnitus Questionnaire",
                    "label": "Slapen",
                    "score": tinnitus_profile.sleep,
                },
                {
                    "source": "Tinnitus Questionnaire",
                    "label": "Emoties",
                    "score": tinnitus_profile.emotions,
                },
            ],
            exercises=[
                "Ademhaling",
                "Bodyscan",
                "Slaapgewoonten",
                "Bewegen",
            ],
            modules=[3, 5],
        )

        # =====================================
        # 6. GELUIDSGEVOELIGHEID
        # =====================================

        sound_score = tinnitus_profile.hyperacusis

        add_mechanism(
            key="sound_sensitivity",
            name="Geluidsgevoeligheid",
            score=sound_score,
            description=(
                "De antwoorden wijzen mogelijk op "
                "verminderde geluidstolerantie. "
                "Dit vraagt om een zorgvuldige beoordeling "
                "van de aard en gevolgen van de "
                "geluidsgevoeligheid."
            ),
            evidence=[
                {
                    "source": "Tinnitus Questionnaire",
                    "label": "Hyperacusis",
                    "score": tinnitus_profile.hyperacusis,
                },
            ],
            exercises=[
                "Geluidsgevoeligheid bespreken",
                "Individueel afgestemde begeleiding",
            ],
            modules=[2, 3],
        )

        # =====================================
        # RANGSCHIKKEN
        # =====================================

        mechanisms.sort(
            key=lambda item: item["score"],
            reverse=True
        )

        return mechanisms