from rest_framework import serializers
from .models import (
    Intake,
    IntentionPlan,
    Vragenlijst1,
    Reflection,
    Action,
    Question,
    Mechanism,
    RouteModule,
    BrainTrainingPlan,
)



class QuestionSerializer(
    serializers.ModelSerializer
):

    class Meta:

        model = Question

        fields = "__all__"

class MechanismSerializer(
    serializers.ModelSerializer
):

    class Meta:

        model = Mechanism

        fields = "__all__"

class RouteModuleSerializer(
    serializers.ModelSerializer
):

    class Meta:

        model = RouteModule

        fields = "__all__"

class IntakeSerializer(serializers.ModelSerializer):

    class Meta:
        model = Intake
        fields = "__all__"

class Vragenlijst1Serializer(serializers.ModelSerializer):
    
    factor1_score = serializers.SerializerMethodField()
    factor2_score = serializers.SerializerMethodField()
    factor3_score = serializers.SerializerMethodField()
    factor4_score = serializers.SerializerMethodField()
    factor5_score = serializers.SerializerMethodField()
    factor6_score = serializers.SerializerMethodField()
    factor7_score = serializers.SerializerMethodField()

    total_score = serializers.SerializerMethodField()

    # Definieer expliciet de keuzevelden met validatie.
    vraag1 = serializers.ChoiceField(choices=["waar", "deels waar", "niet waar"])
    vraag2 = serializers.ChoiceField(choices=["waar", "deels waar", "niet waar"])
    vraag3 = serializers.ChoiceField(choices=["waar", "deels waar", "niet waar"])
    vraag4 = serializers.ChoiceField(choices=["waar", "deels waar", "niet waar"])
    vraag5 = serializers.ChoiceField(choices=["waar", "deels waar", "niet waar"])
    vraag6 = serializers.ChoiceField(choices=["waar", "deels waar", "niet waar"])
    vraag7 = serializers.ChoiceField(choices=["waar", "deels waar", "niet waar"])
    vraag8 = serializers.ChoiceField(choices=["waar", "deels waar", "niet waar"])
    vraag9 = serializers.ChoiceField(choices=["waar", "deels waar", "niet waar"])
    vraag10 = serializers.ChoiceField(choices=["waar", "deels waar", "niet waar"])
    
    vraag11 = serializers.ChoiceField(choices=["waar", "deels waar", "niet waar"])
    vraag12 = serializers.ChoiceField(choices=["waar", "deels waar", "niet waar"])
    vraag13 = serializers.ChoiceField(choices=["waar", "deels waar", "niet waar"])
    vraag14 = serializers.ChoiceField(choices=["waar", "deels waar", "niet waar"])
    vraag15 = serializers.ChoiceField(choices=["waar", "deels waar", "niet waar"])
    vraag16 = serializers.ChoiceField(choices=["waar", "deels waar", "niet waar"])
    vraag17 = serializers.ChoiceField(choices=["waar", "deels waar", "niet waar"])
    
    vraag18 = serializers.ChoiceField(choices=["waar", "deels waar", "niet waar"])
    vraag19 = serializers.ChoiceField(choices=["waar", "deels waar", "niet waar"])
    vraag20 = serializers.ChoiceField(choices=["waar", "deels waar", "niet waar"])
    vraag21 = serializers.ChoiceField(choices=["waar", "deels waar", "niet waar"])
    vraag22 = serializers.ChoiceField(choices=["waar", "deels waar", "niet waar"])
    vraag23 = serializers.ChoiceField(choices=["waar", "deels waar", "niet waar"])
    vraag24 = serializers.ChoiceField(choices=["waar", "deels waar", "niet waar"])
    vraag25 = serializers.ChoiceField(choices=["waar", "deels waar", "niet waar"])
    vraag26 = serializers.ChoiceField(choices=["waar", "deels waar", "niet waar"])
    vraag27 = serializers.ChoiceField(choices=["waar", "deels waar", "niet waar"])
    vraag28 = serializers.ChoiceField(choices=["waar", "deels waar", "niet waar"])
    
    vraag29 = serializers.ChoiceField(choices=["waar", "deels waar", "niet waar"])
    vraag30 = serializers.ChoiceField(choices=["waar", "deels waar", "niet waar"])
    vraag31 = serializers.ChoiceField(choices=["waar", "deels waar", "niet waar"])
    vraag32 = serializers.ChoiceField(choices=["waar", "deels waar", "niet waar"])
    vraag33 = serializers.ChoiceField(choices=["waar", "deels waar", "niet waar"])
    vraag34 = serializers.ChoiceField(choices=["waar", "deels waar", "niet waar"])
    vraag35 = serializers.ChoiceField(choices=["waar", "deels waar", "niet waar"])
    vraag36 = serializers.ChoiceField(choices=["waar", "deels waar", "niet waar"])
    vraag37 = serializers.ChoiceField(choices=["waar", "deels waar", "niet waar"])
    vraag38 = serializers.ChoiceField(choices=["waar", "deels waar", "niet waar"])
    
    vraag39 = serializers.ChoiceField(choices=["waar", "deels waar", "niet waar"])
    vraag40 = serializers.ChoiceField(choices=["waar", "deels waar", "niet waar"])
    vraag41 = serializers.ChoiceField(choices=["waar", "deels waar", "niet waar"])
    vraag42 = serializers.ChoiceField(choices=["waar", "deels waar", "niet waar"])
    vraag43 = serializers.ChoiceField(choices=["waar", "deels waar", "niet waar"])
    vraag44 = serializers.ChoiceField(choices=["waar", "deels waar", "niet waar"])
    vraag45 = serializers.ChoiceField(choices=["waar", "deels waar", "niet waar"])
    vraag46 = serializers.ChoiceField(choices=["waar", "deels waar", "niet waar"])
    vraag47 = serializers.ChoiceField(choices=["waar", "deels waar", "niet waar"])
    vraag48 = serializers.ChoiceField(choices=["waar", "deels waar", "niet waar"])
    
    vraag49 = serializers.ChoiceField(choices=["waar", "deels waar", "niet waar"])
    vraag50 = serializers.ChoiceField(choices=["waar", "deels waar", "niet waar"])
    vraag51 = serializers.ChoiceField(choices=["waar", "deels waar", "niet waar"])
    vraag52 = serializers.ChoiceField(choices=["waar", "deels waar", "niet waar"])


    ANSWER_SCORES = {
        "waar": 2,
        "deels waar": 1,
        "niet waar": 0,
    }

    FACTOR1_QUESTIONS = ['vraag3', 'vraag8', 'vraag13', 'vraag17', 'vraag18', 'vraag37', 'vraag39', 'vraag41', 'vraag44', 'vraag47']
    FACTOR2_QUESTIONS = ['vraag2', 'vraag9', 'vraag14', 'vraag26', 'vraag33', 'vraag38', 'vraag50']
    FACTOR3_QUESTIONS = ['vraag5', 'vraag11', 'vraag13', 'vraag19', 'vraag20', 'vraag21', 'vraag34', 'vraag43']
    FACTOR4_QUESTIONS = ['vraag4', 'vraag12', 'vraag31', 'vraag36']
    FACTOR5_QUESTIONS = ['vraag8', 'vraag16', 'vraag22', 'vraag25', 'vraag28', 'vraag51']
    FACTOR6_QUESTIONS = ['vraag7', 'vraag10', 'vraag15', 'vraag27', 'vraag35']
    FACTOR7_QUESTIONS = ['vraag1', 'vraag20', 'vraag34', 'vraag35', 'vraag48']
    
    REVERSE_SCORED_QUESTIONS = ['vraag1', 'vraag7', 'vraag32', 'vraag40', 'vraag44', 'vraag49', 'vraag52']

    class Meta:
        model = Vragenlijst1
        fields = ['vraag1', 'vraag2', 'vraag3', 'vraag4', 'vraag5', 'vraag6', 'vraag7', 'vraag8', 'vraag9', 'vraag10', 'vraag11',  'vraag12',  'vraag13',  'vraag14',  'vraag15',  'vraag16',  'vraag17',  'vraag18',  'vraag19',  'vraag20',  'vraag21',  'vraag22',  'vraag23',  'vraag24', 'vraag25',  'vraag26', 'vraag27', 'vraag28', 'vraag29', 'vraag30', 'vraag31', 'vraag32', 'vraag33',  'vraag34', 'vraag35', 'vraag36', 'vraag37', 'vraag38', 'vraag39', 'vraag40', 'vraag41',  'vraag42', 'vraag43', 'vraag44', 'vraag45', 'vraag46', 'vraag47', 'vraag48', 'vraag49', 'vraag50', 'vraag51', 'vraag52', 'factor1_score', 'factor2_score', 'factor3_score', 'factor4_score', 'factor5_score', 'factor6_score', 'factor7_score', 'total_score']

    def calculate_score(self, obj, questions):
        """
        Hulpfunctie om de score te berekenen voor een specifieke factor.
        """
        total = 0
        for vraag in questions:
            antwoord = getattr(obj, vraag, None)  # Haal het antwoord op
            score = self.ANSWER_SCORES.get(antwoord, 0)  # Haal de score op (default 0)
            # Controleer of de vraag een omkeervraag is
            if vraag in self.REVERSE_SCORED_QUESTIONS:
                score = 2 - score
            total += score
        return total

    def get_factor1_score(self, obj):
        return self.calculate_score(obj, self.FACTOR1_QUESTIONS)

    def get_factor2_score(self, obj):
        return self.calculate_score(obj, self.FACTOR2_QUESTIONS)
    
    def get_factor3_score(self, obj):
        return self.calculate_score(obj, self.FACTOR3_QUESTIONS)
    
    def get_factor4_score(self, obj):
        return self.calculate_score(obj, self.FACTOR4_QUESTIONS)
    
    def get_factor5_score(self, obj):
        return self.calculate_score(obj, self.FACTOR5_QUESTIONS)
    
    def get_factor6_score(self, obj):
        return self.calculate_score(obj, self.FACTOR6_QUESTIONS)
    
    def get_factor7_score(self, obj):
        return self.calculate_score(obj, self.FACTOR7_QUESTIONS)

    def get_total_score(self, obj):
        return self.get_factor1_score(obj) + self.get_factor2_score(obj) + + self.get_factor3_score(obj) + + self.get_factor4_score(obj) + + self.get_factor5_score(obj) + + self.get_factor6_score(obj) + + self.get_factor7_score(obj)




class ReflectionSerializer(serializers.ModelSerializer):

    class Meta:
        model = Reflection

        fields = [
            "id",
            "lesson",
            "selected_insight",
            "personal_insight",
            "relevance",
            "created_at",
        ]

        read_only_fields = [
            "id",
            "created_at",
        ]


class ActionSerializer(serializers.ModelSerializer):

    class Meta:
        model = Action

        fields = [
            "id",
            "lesson",
            "action",
            "completed",
            "created_at",
        ]

        read_only_fields = [
            "id",
            "created_at",
        ]

class IntentionPlanSerializer(
    serializers.ModelSerializer
):

    class Meta:

        model = IntentionPlan

        fields = "__all__"

class BrainTrainingPlanSerializer(
    serializers.ModelSerializer
):

    class Meta:

        model = BrainTrainingPlan

        fields = [
            "id",
            "title",
            "exercises",
            "goal",
            "frequency",
            "evaluation",
            "active",
            "created_at",
            "updated_at",
        ]

        read_only_fields = [
            "id",
            "created_at",
            "updated_at",
        ]