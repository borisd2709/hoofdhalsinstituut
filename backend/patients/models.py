
# Create your models here.
from django.db import models


class Intake(models.Model):

    # klachten

    main_complaint = models.CharField(
        max_length=100
    )

    duration = models.CharField(
        max_length=100
    )

    tinnitus_changes_jaw = models.BooleanField(
        default=False
    )

    tinnitus_changes_neck = models.BooleanField(
        default=False
    )

    tinnitus_loudness = models.IntegerField(
        default=0
    )

    tinnitus_distress = models.IntegerField(
        default=0
    )

    # lichamelijk

    clenching = models.IntegerField(
        default=0
    )

    grinding = models.IntegerField(
        default=0
    )

    neck_pain = models.IntegerField(
        default=0
    )

    # arousal

    stress_score = models.IntegerField(
        default=0
    )

    sleep_quality = models.IntegerField(
        default=0
    )

    fatigue = models.IntegerField(
        default=0
    )

    concentration = models.IntegerField(
        default=0
    )

    hypervigilance = models.IntegerField(
        default=0
    )

    fear = models.IntegerField(
    default=0
    )

    fear_limitations = models.IntegerField(
    default=0
    )

    # vermijden

    avoidance = models.IntegerField(
        default=0
    )

    fear_of_sound = models.IntegerField(
        default=0
    )

    activity_restriction = models.IntegerField(
        default=0
    )

    # actualize

    self_efficacy = models.IntegerField(
        default=0
    )

    sense_of_purpose = models.IntegerField(
        default=0
    )

    value_direction = models.IntegerField(
        default=0
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    activity_restriction = models.IntegerField(
        default=0
    )

    def __str__(self):
        return self.main_complaint


class ProfileScore(models.Model):

    intake = models.OneToOneField(
        Intake,
        on_delete=models.CASCADE,
        related_name="profile"
    )

    hypervigilance = models.IntegerField(
        default=0
    )

    catastrophizing = models.IntegerField(
        default=0
    )
    
    fear = models.IntegerField(
    default=0
    )

    fear_limitations = models.IntegerField(
    default=0
    )

    avoidance = models.IntegerField(
        default=0
    )

    somatic = models.IntegerField(
        default=0
    )

    arousal = models.IntegerField(
        default=0
    )

    actualize_readiness = models.IntegerField(
        default=0
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"Profile {self.intake.id}"

    
class TinnitusProfile(models.Model):

    intake = models.OneToOneField(
        Intake,
        on_delete=models.CASCADE,
        null=True,
    blank=True,
        related_name="tinnitus_profile"
    )

    emotions = models.IntegerField(default=0)

    participation = models.IntegerField(default=0)

    cognition = models.IntegerField(default=0)

    somatic = models.IntegerField(default=0)

    sleep = models.IntegerField(default=0)

    hyperacusis = models.IntegerField(default=0)

    selection = models.IntegerField(default=0)

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"TinnitusProfile {self.id}"

class Vragenlijst1(models.Model):
    CHOICES = [
        ("waar", "Waar"),
        ("deels waar", "Deels Waar"),
        ("niet waar", "Niet Waar"),
    ]

    vraag1 = models.CharField(max_length=50, choices=CHOICES)
    vraag2 = models.CharField(max_length=50, choices=CHOICES)
    vraag3 = models.CharField(max_length=50, default="niet gespecificeerd")
    vraag4 = models.CharField(max_length=50, default="niet gespecificeerd")
    vraag5 = models.CharField(max_length=50, default="niet gespecificeerd")
    vraag6 = models.CharField(max_length=50, default="niet gespecificeerd")
    vraag7 = models.CharField(max_length=50, default="niet gespecificeerd")
    vraag8 = models.CharField(max_length=50, choices=CHOICES)
    vraag9 = models.CharField(max_length=50, choices=CHOICES)
    vraag10 = models.CharField(max_length=50, choices=CHOICES)
    vraag11 = models.CharField(max_length=50, default="niet gespecificeerd")
    vraag12 = models.CharField(max_length=50, default="niet gespecificeerd")
    vraag13 = models.CharField(max_length=50, default="niet gespecificeerd")
    vraag14 = models.CharField(max_length=50, default="niet gespecificeerd")
    vraag15 = models.CharField(max_length=50, default="niet gespecificeerd")
    vraag16 = models.CharField(max_length=50, default="niet gespecificeerd")
    vraag17 = models.CharField(max_length=50, default="niet gespecificeerd")
   
   
   
    vraag18 = models.CharField(max_length=50, default="niet gespecificeerd")
    vraag19 = models.CharField(max_length=50, default="niet gespecificeerd")
    vraag20 = models.CharField(max_length=50, default="niet gespecificeerd")
    vraag21 = models.CharField(max_length=50, default="niet gespecificeerd")
    vraag22 = models.CharField(max_length=50, default="niet gespecificeerd")
    vraag23 = models.CharField(max_length=50, default="niet gespecificeerd")
    vraag24 = models.CharField(max_length=50, default="niet gespecificeerd")
    vraag25 = models.CharField(max_length=50, default="niet gespecificeerd")
    vraag26 = models.CharField(max_length=50, default="niet gespecificeerd")
    vraag27 = models.CharField(max_length=50, default="niet gespecificeerd")
    vraag28 = models.CharField(max_length=50, default="niet gespecificeerd")
   
   
   
    vraag29 = models.CharField(max_length=50, default="niet gespecificeerd")
    vraag30 = models.CharField(max_length=50, default="niet gespecificeerd")
    vraag31 = models.CharField(max_length=50, default="niet gespecificeerd")
    vraag32 = models.CharField(max_length=50, default="niet gespecificeerd")
    vraag33 = models.CharField(max_length=50, default="niet gespecificeerd")
    vraag34 = models.CharField(max_length=50, default="niet gespecificeerd")
    vraag35 = models.CharField(max_length=50, default="niet gespecificeerd")
    vraag36 = models.CharField(max_length=50, default="niet gespecificeerd")
    vraag37 = models.CharField(max_length=50, default="niet gespecificeerd")
    vraag38 = models.CharField(max_length=50, default="niet gespecificeerd")
   
   
   
    vraag39 = models.CharField(max_length=50, default="niet gespecificeerd")
    vraag40 = models.CharField(max_length=50, default="niet gespecificeerd")
   
    vraag41 = models.CharField(max_length=50, default="niet gespecificeerd")
    vraag42 = models.CharField(max_length=50, default="niet gespecificeerd")
    vraag43 = models.CharField(max_length=50, default="niet gespecificeerd")
    vraag44 = models.CharField(max_length=50, default="niet gespecificeerd")
    vraag45 = models.CharField(max_length=50, default="niet gespecificeerd")
    vraag46 = models.CharField(max_length=50, default="niet gespecificeerd")
    vraag47 = models.CharField(max_length=50, default="niet gespecificeerd")
    vraag48 = models.CharField(max_length=50, default="niet gespecificeerd")
   
   
   
    vraag49 = models.CharField(max_length=50, default="niet gespecificeerd")
    vraag50 = models.CharField(max_length=50, default="niet gespecificeerd")
    vraag51 = models.CharField(max_length=50, default="niet gespecificeerd")
    vraag52 = models.CharField(max_length=50, default="niet gespecificeerd")


    vraag11 = models.CharField(max_length=50, default="niet gespecificeerd")
    vraag12 = models.CharField(max_length=50, default="niet gespecificeerd")
    vraag13 = models.CharField(max_length=50, default="niet gespecificeerd")
    vraag14 = models.CharField(max_length=50, default="niet gespecificeerd")
    vraag15 = models.CharField(max_length=50, default="niet gespecificeerd")
    vraag16 = models.CharField(max_length=50, default="niet gespecificeerd")
    vraag17 = models.CharField(max_length=50, default="niet gespecificeerd")
   
   
   
    vraag18 = models.CharField(max_length=50, default="niet gespecificeerd")
    vraag19 = models.CharField(max_length=50, default="niet gespecificeerd")
    vraag20 = models.CharField(max_length=50, default="niet gespecificeerd")
    vraag21 = models.CharField(max_length=50, default="niet gespecificeerd")
    vraag22 = models.CharField(max_length=50, default="niet gespecificeerd")
    vraag23 = models.CharField(max_length=50, default="niet gespecificeerd")
    vraag24 = models.CharField(max_length=50, default="niet gespecificeerd")
    vraag25 = models.CharField(max_length=50, default="niet gespecificeerd")
    vraag26 = models.CharField(max_length=50, default="niet gespecificeerd")
    vraag27 = models.CharField(max_length=50, default="niet gespecificeerd")
    vraag28 = models.CharField(max_length=50, default="niet gespecificeerd")
   
   
   
    vraag29 = models.CharField(max_length=50, default="niet gespecificeerd")
    vraag30 = models.CharField(max_length=50, default="niet gespecificeerd")
    vraag31 = models.CharField(max_length=50, default="niet gespecificeerd")
    vraag32 = models.CharField(max_length=50, default="niet gespecificeerd")
    vraag33 = models.CharField(max_length=50, default="niet gespecificeerd")
    vraag34 = models.CharField(max_length=50, default="niet gespecificeerd")
    vraag35 = models.CharField(max_length=50, default="niet gespecificeerd")
    vraag36 = models.CharField(max_length=50, default="niet gespecificeerd")
    vraag37 = models.CharField(max_length=50, default="niet gespecificeerd")
    vraag38 = models.CharField(max_length=50, default="niet gespecificeerd")
   
   
   
    vraag39 = models.CharField(max_length=50, default="niet gespecificeerd")
    vraag40 = models.CharField(max_length=50, default="niet gespecificeerd")
   
    vraag41 = models.CharField(max_length=50, default="niet gespecificeerd")
    vraag42 = models.CharField(max_length=50, default="niet gespecificeerd")
    vraag43 = models.CharField(max_length=50, default="niet gespecificeerd")
    vraag44 = models.CharField(max_length=50, default="niet gespecificeerd")
    vraag45 = models.CharField(max_length=50, default="niet gespecificeerd")
    vraag46 = models.CharField(max_length=50, default="niet gespecificeerd")
    vraag47 = models.CharField(max_length=50, default="niet gespecificeerd")
    vraag48 = models.CharField(max_length=50, default="niet gespecificeerd")
   
   
   
    vraag49 = models.CharField(max_length=50, default="niet gespecificeerd")
    vraag50 = models.CharField(max_length=50, default="niet gespecificeerd")
    vraag51 = models.CharField(max_length=50, default="niet gespecificeerd")
    vraag52 = models.CharField(max_length=50, default="niet gespecificeerd")

    def __str__(self):
        return f"Vragenlijst1 {self.id}" 

    from django.db import models


class Reflection(models.Model):

    lesson = models.CharField(
        max_length=255
    )

    selected_insight = models.TextField()

    personal_insight = models.TextField()

    relevance = models.IntegerField()

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.lesson

class Action(models.Model):

    lesson = models.CharField(
        max_length=255
    )

    action = models.TextField()

    completed = models.BooleanField(
        default=False
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.action[:50]

class Question(models.Model):

    lesson = models.CharField(
        max_length=255
    )

    question = models.TextField()

    created_at = models.DateTimeField(
        auto_now_add=True
    )

class Insight(models.Model):

    lesson = models.CharField(
        max_length=255
    )

    title = models.CharField(
        max_length=255
    )

    selected = models.BooleanField(
        default=False
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

class MechanismCalculator:

    def calculate(profile):

        mechanisms = []

        if profile["cognition"] >= 60:

            mechanisms.append(
                "catastroferen"
            )

        if profile["emotions"] >= 60:

            mechanisms.append(
                "angst"
            )

        if profile["hyperacusis"] >= 60:

            mechanisms.append(
                "hypervigilantie"
            )

        if profile["participation"] >= 60:

            mechanisms.append(
                "disuse"
            )

        return mechanisms

class Mechanism(models.Model):

    name = models.CharField(
        max_length=100
    )

    score = models.IntegerField()

    description = models.TextField(
        blank=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.name

class RouteModule(models.Model):

    module_number = models.IntegerField()

    title = models.CharField(
        max_length=255
    )

    mechanism = models.CharField(
        max_length=255
    )

    reason = models.TextField()

    goal = models.TextField(
        blank=True
    )

    intervention = models.TextField(
        blank=True
    )

    active = models.BooleanField(
        default=True
    )

    def __str__(self):
        return (
            f"Module {self.module_number} - "
            f"{self.title}"
        )
class IntentionPlan(models.Model):

    category = models.CharField(
        max_length=255
    )

    active = models.BooleanField(
        default=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.category

class BrainTrainingPlan(models.Model):

    title = models.CharField(
        max_length=255,
        default="Mijn Breintrainingsplan"
    )

    exercises = models.JSONField(
        default=list
    )

    goal = models.TextField(
        blank=True
    )

    frequency = models.CharField(
        max_length=100,
        blank=True
    )

    evaluation = models.TextField(
        blank=True
    )

    active = models.BooleanField(
        default=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    def __str__(self):
        return self.title