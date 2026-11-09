def generate_learning_route(profile):

    modules = []

    if profile.cognition >= 60:

        modules.append({
            "module": 3,
            "title": "Zelflerend vermogen brein",
            "why": "Cognities lijken een belangrijke rol te spelen.",
        })

    if profile.emotions >= 60:

        modules.append({
            "module": 2,
            "title": "Fight / Flight",
            "why": "Emotionele belasting lijkt verhoogd.",
        })

    if profile.sleep >= 60:

        modules.append({
            "module": 5,
            "title": "Leefstijl & Herstel",
            "why": "Slaap lijkt beïnvloed door tinnitus.",
        })

    if profile.participation >= 60:

        modules.append({
            "module": 6,
            "title": "Actualize",
            "why": "Tinnitus lijkt invloed te hebben op dagelijks functioneren.",
        })

    return modules