class RouteBuilder:

    """
    Bouwt een persoonlijke ontwikkelroute
    op basis van de berekende mechanismen.

    De kernmodules blijven beschikbaar.
    De mechanismen bepalen de prioriteiten.
    """

    MODULES = {
        1: {
            "title": "Wat is tinnitus?",
            "phase": "Omvallen begrijpen",
        },
        2: {
            "title": "Stress, angst en hypervigilantie",
            "phase": "Omvallen begrijpen",
        },
        3: {
            "title": "Het zelflerend vermogen van het brein",
            "phase": "Lichaamsgericht herstel",
        },
        4: {
            "title": "Zelfhelend vermogen en gedragsverandering",
            "phase": "Lichaamsgericht herstel",
        },
        5: {
            "title": "Leefstijl en integratie",
            "phase": "Lichaamsgericht herstel",
        },
        6: {
            "title": "Actualize",
            "phase": "Intentioneel leven",
        },
    }

    MECHANISM_PRIORITY = {
        "fear_catastrophizing": {
            "modules": [2, 3],
            "reason": (
                "Aandacht voor angst, verwachtingen "
                "en emotionele regulatie."
            ),
        },
        "hypervigilance_selection": {
            "modules": [2, 3],
            "reason": (
                "Aandacht voor selectieve aandacht, "
                "filtering en breintraining."
            ),
        },
        "avoidance_participation": {
            "modules": [3, 4, 6],
            "reason": (
                "Aandacht voor exposure, gedragsverandering "
                "en betekenisvolle activiteiten."
            ),
        },
        "somatic": {
            "modules": [3, 5],
            "reason": (
                "Aandacht voor lichaamsbewustzijn "
                "en mogelijke kaak- en nekfactoren."
            ),
        },
        "stress_recovery": {
            "modules": [3, 5],
            "reason": (
                "Aandacht voor ontspanning, slaap "
                "en herstel."
            ),
        },
        "sound_sensitivity": {
            "modules": [2, 3],
            "reason": (
                "Aandacht voor geluidstolerantie "
                "en zorgvuldig afgestemde begeleiding."
            ),
        },
    }

    @staticmethod
    def build(mechanisms):

        # =====================================
        # BASISROUTE
        # =====================================

        route = {}

        for number, module in RouteBuilder.MODULES.items():

            route[number] = {
                "module": number,
                "title": module["title"],
                "phase": module["phase"],
                "priority": 0,
                "reasons": [],
                "recommended": False,
                "completed": False,
            }

        # =====================================
        # MECHANISMEN VERWERKEN
        # =====================================

        for mechanism in mechanisms:

            key = mechanism.get("key")

            score = mechanism.get("score", 0)

            if key not in RouteBuilder.MECHANISM_PRIORITY:
                continue

            # Alleen verhoogde aandachtspunten
            # beïnvloeden de prioriteit.
            if score < 60:
                continue

            configuration = (
                RouteBuilder.MECHANISM_PRIORITY[key]
            )

            for module_number in configuration["modules"]:

                route[module_number]["priority"] += score

                route[module_number]["reasons"].append(
                    configuration["reason"]
                )

                route[module_number]["recommended"] = True

        # =====================================
        # PRIORITEIT NORMALISEREN
        # =====================================

        maximum = max(
            (item["priority"] for item in route.values()),
            default=0
        )

        for item in route.values():

            if maximum > 0:

                item["priority"] = round(
                    item["priority"] / maximum * 100
                )

            # Dubbele redenen verwijderen
            item["reasons"] = list(
                dict.fromkeys(item["reasons"])
            )

        # =====================================
        # VOLGORDE
        # =====================================

        # De vaste cursusvolgorde blijft behouden.
        return sorted(
            route.values(),
            key=lambda item: item["module"]
        )