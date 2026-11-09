class MechanismCalculator:

    @staticmethod
    def calculate(profile):

        mechanisms = []

        if profile.cognition >= 60:

            mechanisms.append({
                "name": "Catastroferen",
                "score": profile.cognition,
                "description": (
                    "Je antwoorden wijzen erop dat je "
                    "mogelijk veel nadenkt over tinnitus "
                    "of je zorgen maakt over de gevolgen."
                ),
            })

        if profile.emotions >= 60:

            mechanisms.append({
                "name": "Angst",
                "score": profile.emotions,
                "description": (
                    "Emoties lijken een belangrijke rol "
                    "te spelen bij jouw klachten."
                ),
            })

        if (
            profile.hyperacusis >= 60
            or profile.selection >= 60
        ):

            mechanisms.append({
                "name": "Hypervigilantie",
                "score": max(
                    profile.hyperacusis,
                    profile.selection,
                ),
                "description": (
                    "Het brein lijkt voortdurend alert "
                    "op geluiden en lichamelijke signalen."
                ),
            })

        if (
            profile.participation >= 60
            or profile.somatic >= 60
        ):

            mechanisms.append({
                "name": "Disuse",
                "score": max(
                    profile.participation,
                    profile.somatic,
                ),
                "description": (
                    "Tinnitus lijkt invloed te hebben "
                    "op activiteiten en belastbaarheid."
                ),
            })

        return mechanisms