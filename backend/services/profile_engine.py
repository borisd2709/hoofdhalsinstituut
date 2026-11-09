def calculate_profile(intake):

    jaw_score = 0

    if intake.tinnitus_changes_jaw:
        jaw_score += 40

    if intake.clenching >= 3:
        jaw_score += 30

    if intake.grinding >= 3:
        jaw_score += 15

    if intake.neck_pain >= 5:
        jaw_score += 15

    neck_score = 0

    if intake.neck_pain >= 5:
        neck_score += 50

    stress_score = intake.stress_score * 10

    sleep_score = max(
        0,
        100 - (intake.sleep_quality * 10)
    )

    return {
        "jaw_score": min(jaw_score, 100),
        "neck_score": min(neck_score, 100),
        "stress_score": stress_score,
        "sleep_score": sleep_score,
    }