class RouteBuilder:

    @staticmethod
    def build(mechanisms):

        routes = []

        mechanism_names = [
            mechanism["name"]
            for mechanism in mechanisms
        ]

        if "Catastroferen" in mechanism_names:

            routes.append({
                "module_number": 1,
                "title": "Educatie",
                "mechanism": "Catastroferen",
                "reason": (
                    "Begrijpen hoe tinnitus ontstaat, "
                    "hoe het brein werkt en waarom "
                    "klachten beïnvloedbaar zijn."
                ),
            })

        if "Angst" in mechanism_names:

            routes.append({
                "module_number": 2,
                "title": "Fight / Flight",
                "mechanism": "Angst",
                "reason": (
                    "Stress, arousal en angst begrijpen."
                ),
            })

            routes.append({
                "module_number": 3,
                "title": "Zelflerend vermogen van het brein",
                "mechanism": "Angst",
                "reason": (
                    "Exposure en neuroplasticiteit."
                ),
            })

        if "Hypervigilantie" in mechanism_names:

            exists = any(
                route["module_number"] == 3
                for route in routes
            )

            if not exists:

                routes.append({
                    "module_number": 3,
                    "title": "Zelflerend vermogen van het brein",
                    "mechanism": "Hypervigilantie",
                    "reason": (
                        "Voelen, ontspannen en exposure."
                    ),
                })

        if "Disuse" in mechanism_names:

            routes.append({
                "module_number": 5,
                "title": "Leefstijl & Herstel",
                "mechanism": "Disuse",
                "reason": (
                    "Belastbaarheid en herstel verbeteren."
                ),
            })

            routes.append({
                "module_number": 6,
                "title": "Actualize",
                "mechanism": "Disuse",
                "reason": (
                    "Participeren en betekenisvolle activiteiten."
                ),
            })

        routes.append({
            "module_number": 4,
            "title": "Coping & Veerkracht",
            "mechanism": "Volhouden",
            "reason": (
                "Omgaan met terugval, motivatie "
                "en actieve coping."
            ),
        })

        routes.sort(
            key=lambda x: x["module_number"]
        )

        return routes