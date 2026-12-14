import profile

from django.shortcuts import render

# Create your views here.
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Intake, ProfileScore, TinnitusProfile, Reflection, Action, Question, Mechanism, RouteModule, TinnitusProfile, IntentionPlan, BrainTrainingPlan
from .serializers import IntakeSerializer, Vragenlijst1Serializer, ReflectionSerializer, ActionSerializer, MechanismSerializer, RouteModuleSerializer, QuestionSerializer, IntentionPlanSerializer, BrainTrainingPlanSerializer
from rest_framework import status
from .services.profile_engine import calculate_profile
from .services.profile_engine import (
    determine_factors,
    explain_profile,
    generate_conclusions,
    recommend_next_steps,
)


from .services.tinnitus_profile_engine import (
    create_tinnitus_profile,
    determine_tinnitus_factors,
    generate_tinnitus_summary,
    generate_tinnitus_guidance,
     DOMAIN_LABELS,
    DOMAIN_EXPLANATIONS,
)

from .services.learning_route_engine import (
    generate_learning_route,
)



from .services.mechanism_calculator import (
    MechanismCalculator,
)

from .services.route_builder import (
    RouteBuilder
)


class DashboardView(APIView):

    def get(self, request):

        # Laatst ingevulde intake ophalen
        intake = (
            Intake.objects
            .order_by("-id")
            .first()
        )

        if intake is None:
            return Response(
                {
                    "message": "Er is nog geen intake beschikbaar."
                },
                status=status.HTTP_404_NOT_FOUND
            )

        # Profiel ophalen
        # Als er nog geen profiel is, wordt het berekend.
        profile, created = ProfileScore.objects.get_or_create(
            intake=intake,
            defaults=calculate_profile(intake)
        )

        # Bestaande scores ophalen
        scores = {
            "catastrophizing": profile.catastrophizing,
            "fear": profile.fear,
            "hypervigilance": profile.hypervigilance,
            "avoidance": profile.avoidance,
            "somatic": profile.somatic,
            "arousal": profile.arousal,
            "actualize_readiness": profile.actualize_readiness,
        }

        # Belangrijkste factoren
        top_factors = determine_factors(scores)

        # Persoonlijke uitleg
        explanations = explain_profile(scores)

        # Samenvatting
        conclusion = generate_conclusions(scores)

        # Aanbevolen vervolgstappen
        recommendations = recommend_next_steps(scores)

        # API-response
        return Response({

            "intakeId": intake.id,

            "catastrophizing": scores["catastrophizing"],

            "fear": scores["fear"],

            "hypervigilance": scores["hypervigilance"],

            "avoidance": scores["avoidance"],

            "somatic": scores["somatic"],

            "arousal": scores["arousal"],

            "actualizeReadiness": scores[
                "actualize_readiness"
            ],

            "topFactors": top_factors,

            "explanations": explanations,

            "conclusion": conclusion,

            "recommendations": recommendations,

        })

class IntakeView(APIView):

    def post(self, request):
        serializer = IntakeSerializer(data=request.data)

        if serializer.is_valid():
            intake = serializer.save()
            scores = calculate_profile(intake)
            ProfileScore.objects.create(

    intake=intake,

    catastrophizing=scores[
        "catastrophizing"
    ],

    fear=scores[
        "fear"
    ],

    hypervigilance=scores[
        "hypervigilance"
    ],

    avoidance=scores[
        "avoidance"
    ],

    somatic=scores[
        "somatic"
    ],

    arousal=scores[
        "arousal"
    ],

    actualize_readiness=scores[
        "actualize_readiness"
    ],
)
            return Response(
                IntakeSerializer(intake).data,
                status=status.HTTP_201_CREATED,
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST,
        )


class IntakeDashboardView(APIView):

    def get(self, request, intake_id):

        intake = Intake.objects.get(
            id=intake_id
        )

        profile = intake.profile

        scores = {

            "hypervigilance":
                profile.hypervigilance,

            "fear":
                profile.fear,

            "fear_limitations":
                profile.fear_limitations,

            "avoidance":
                profile.avoidance,

            "somatic":
                profile.somatic,

            "arousal":
                profile.arousal,

            "actualize_readiness":
                profile.actualize_readiness,
        }

        return Response({

            "hypervigilance":
                profile.hypervigilance,

            "avoidance":
                profile.avoidance,

            "somatic":
                profile.somatic,

            "arousal":
                profile.arousal,

            "fear":
                profile.fear,

            "fear_limitations":
                profile.fear_limitations,

            "actualizeReadiness":
                profile.actualize_readiness,

            "topFactors":
                determine_factors(scores),

            "explanations":
                explain_profile(scores),

            "conclusion":
                generate_conclusions(scores),

            "recommendations":
                recommend_next_steps(scores),
        })

class TinnitusProfileView(APIView):

    def get(self, request):

        # =====================================
        # LAATSTE TINNITUSPROFIEL OPHALEN
        # =====================================

        profile = (
            TinnitusProfile.objects
            .order_by("-id")
            .first()
        )

        if profile is None:

            return Response(
                {
                    "message": (
                        "Er is nog geen tinnitusprofiel "
                        "beschikbaar. Vul eerst de "
                        "Tinnitus Questionnaire in."
                    )
                },
                status=status.HTTP_404_NOT_FOUND
            )

        # =====================================
        # SCORES
        # =====================================

        scores = {
            "emotions": profile.emotions,
            "participation": profile.participation,
            "cognition": profile.cognition,
            "somatic": profile.somatic,
            "sleep": profile.sleep,
            "hyperacusis": profile.hyperacusis,
            "selection": profile.selection,
        }

        # =====================================
        # BELANGRIJKSTE UITDAGINGEN
        # =====================================

        top_factors = determine_tinnitus_factors(
            profile
        )

        # =====================================
        # PERSOONLIJKE SAMENVATTING
        # =====================================

        summary = generate_tinnitus_summary(
            profile
        )

        # =====================================
        # BEGELEIDINGSADVIEZEN
        # =====================================

        guidance = generate_tinnitus_guidance(
            profile
        )

        # =====================================
        # UITLEG PER DOMEIN
        # =====================================

        domains = []

        for key, label in DOMAIN_LABELS.items():

            domains.append({
                "key": key,
                "label": label,
                "score": scores[key],
                "explanation": DOMAIN_EXPLANATIONS[key],
            })

        # =====================================
        # ONTWIKKELROUTE
        # =====================================

        learning_route = generate_learning_route(
            profile
        )

        # =====================================
        # API RESPONSE
        # =====================================

        return Response({

            "profileId": profile.id,

            "intakeId": profile.intake_id,

            # Scores
            "emotions": scores["emotions"],
            "participation": scores["participation"],
            "cognition": scores["cognition"],
            "somatic": scores["somatic"],
            "sleep": scores["sleep"],
            "hyperacusis": scores["hyperacusis"],
            "selection": scores["selection"],

            # Domeinen met uitleg
            "domains": domains,

            # Drie belangrijkste uitdagingen
            "topFactors": top_factors,

            # Persoonlijke samenvatting
            "summary": summary,

            # Begeleidingsadviezen
            "guidance": guidance,

            # Ontwikkelroute
            "learningRoute": learning_route,

        })
class Vragenlijst1View(APIView):

    def post(self, request):

        serializer = Vragenlijst1Serializer(
            data=request.data
        )

        if serializer.is_valid():

            vragenlijst = serializer.save()

            scores = Vragenlijst1Serializer(
                vragenlijst
            ).data

            intake = Intake.objects.latest("id")

            create_tinnitus_profile(
                intake,
                scores
            )

            return Response(
                scores,
                status=201
            )

        return Response(
            serializer.errors,
            status=400
        )
class ReflectionView(APIView):

    def get(self, request):

        reflections = Reflection.objects.all()

        serializer = ReflectionSerializer(
            reflections,
            many=True
        )

        return Response(
            serializer.data
        )

    def post(self, request):

        serializer = ReflectionSerializer(
            data=request.data
        )

        if serializer.is_valid():

            serializer.save()

            return Response(
                serializer.data,
                status=201
            )

        return Response(
            serializer.errors,
            status=400
        )

class ActionView(APIView):

    def get(self, request):

        actions = Action.objects.all()

        serializer = ActionSerializer(
            actions,
            many=True
        )

        return Response(
            serializer.data
        )

    def post(self, request):

        serializer = ActionSerializer(
            data=request.data
        )

        if serializer.is_valid():

            serializer.save()

            return Response(
                serializer.data,
                status=201
            )

        return Response(
            serializer.errors,
            status=400
        )

from django.shortcuts import get_object_or_404


class ActionDetailView(APIView):

    def patch(self, request, action_id):

        action = get_object_or_404(
            Action,
            id=action_id
        )

        serializer = ActionSerializer(
            action,
            data=request.data,
            partial=True
        )

        if serializer.is_valid():

            serializer.save()

            return Response(
                serializer.data,
                status=status.HTTP_200_OK
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )
    
class MechanismView(APIView):

    def get(self, request):

        tinnitus_profile = (
            TinnitusProfile.objects
            .select_related("intake")
            .order_by("-id")
            .first()
        )

        if tinnitus_profile is None:
            return Response(
                {
                    "message": (
                        "Er is nog geen tinnitusprofiel "
                        "beschikbaar."
                    )
                },
                status=status.HTTP_404_NOT_FOUND
            )

        intake = tinnitus_profile.intake

        try:
            intake_profile = intake.profile

        except ProfileScore.DoesNotExist:
            return Response(
                {
                    "message": (
                        "Er is nog geen intakeprofiel "
                        "beschikbaar."
                    )
                },
                status=status.HTTP_404_NOT_FOUND
            )

        mechanisms = MechanismCalculator.calculate(
            intake_profile,
            tinnitus_profile
        )

        return Response({
            "intakeId": intake.id,
            "tinnitusProfileId": tinnitus_profile.id,
            "mechanisms": mechanisms,
            "topMechanisms": mechanisms[:3],
        })

class RouteView(APIView):

    def get(self, request):

        tinnitus_profile = (
            TinnitusProfile.objects
            .select_related("intake")
            .order_by("-id")
            .first()
        )

        if tinnitus_profile is None:

            return Response(
                {
                    "message": (
                        "Er is nog geen tinnitusprofiel "
                        "beschikbaar."
                    )
                },
                status=status.HTTP_404_NOT_FOUND
            )

        intake = tinnitus_profile.intake

        try:
            intake_profile = intake.profile

        except ProfileScore.DoesNotExist:

            return Response(
                {
                    "message": (
                        "Er is nog geen intakeprofiel "
                        "beschikbaar."
                    )
                },
                status=status.HTTP_404_NOT_FOUND
            )

        mechanisms = MechanismCalculator.calculate(
            intake_profile,
            tinnitus_profile
        )

        route = RouteBuilder.build(
            mechanisms
        )

        return Response({
            "intakeId": intake.id,
            "route": route,
        })


class DossierView(APIView):

    def get(self, request):

        # =====================================
        # REFLECTIES, ACTIES EN VRAGEN
        # =====================================

        reflections = Reflection.objects.all().order_by("-id")

        actions = Action.objects.all().order_by("-id")

        questions = Question.objects.all().order_by("-id")

        # =====================================
        # TINNITUSPROFIEL
        # =====================================

        tinnitus_profile = (
            TinnitusProfile.objects
            .select_related("intake")
            .order_by("-id")
            .first()
        )

        mechanisms = []
        route = []

        # =====================================
        # MECHANISMEN EN ONTWIKKELROUTE
        # =====================================

        if tinnitus_profile:

            intake = tinnitus_profile.intake

            try:
                intake_profile = intake.profile

            except ProfileScore.DoesNotExist:
                intake_profile = None

            if intake_profile:

                mechanisms = MechanismCalculator.calculate(
                    intake_profile,
                    tinnitus_profile
                )

                route = RouteBuilder.build(
                    mechanisms
                )

        # =====================================
        # RESPONSE
        # =====================================

        return Response({

            "insights": ReflectionSerializer(
                reflections,
                many=True
            ).data,

            "actions": ActionSerializer(
                actions,
                many=True
            ).data,

            "questions": QuestionSerializer(
                questions,
                many=True
            ).data,

            "mechanisms": mechanisms,

            "route": route,

        })


class IntentionPlanView(APIView):

    def get(self, request):

        plans = (
            IntentionPlan.objects.all()
        )

        serializer = (
            IntentionPlanSerializer(
                plans,
                many=True
            )
        )

        return Response(
            serializer.data
        )

    def post(self, request):

        serializer = (
            IntentionPlanSerializer(
                data=request.data
            )
        )

        if serializer.is_valid():

            serializer.save()

            return Response(
                serializer.data,
                status=201
            )

        return Response(
            serializer.errors,
            status=400
        )

class BrainTrainingPlanView(APIView):

    def get(self, request):

        plan = (
            BrainTrainingPlan.objects
            .order_by("-id")
            .first()
        )

        if plan is None:
            return Response(
                {
                    "message": "Nog geen breintrainingsplan beschikbaar."
                },
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = BrainTrainingPlanSerializer(plan)

        return Response(serializer.data)

    def post(self, request):

        serializer = BrainTrainingPlanSerializer(
            data=request.data
        )

        if serializer.is_valid():

            plan = serializer.save()

            return Response(
                BrainTrainingPlanSerializer(plan).data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    def patch(self, request):

        plan = (
            BrainTrainingPlan.objects
            .order_by("-id")
            .first()
        )

        if plan is None:
            return Response(
                {
                    "message": "Geen bestaand plan gevonden."
                },
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = BrainTrainingPlanSerializer(
            plan,
            data=request.data,
            partial=True
        )

        if serializer.is_valid():

            plan = serializer.save()

            return Response(
                BrainTrainingPlanSerializer(plan).data,
                status=status.HTTP_200_OK
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )