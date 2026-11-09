from django.shortcuts import render

# Create your views here.
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Intake, ProfileScore, TinnitusProfile, Reflection, Action, Question, Mechanism, RouteModule, TinnitusProfile
from .serializers import IntakeSerializer, Vragenlijst1Serializer, ReflectionSerializer, ActionSerializer, MechanismSerializer, RouteModuleSerializer, QuestionSerializer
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

        intake = Intake.objects.latest("id")

        profile = intake.profile

        scores = {
            "jaw_score": profile.jaw_score,
            "neck_score": profile.neck_score,
            "stress_score": profile.stress_score,
            "sleep_score": profile.sleep_score,
        }

        return Response({
            "jawScore": profile.jaw_score,
            "neckScore": profile.neck_score,
            "stressScore": profile.stress_score,
            "sleepScore": profile.sleep_score,

            "topFactors": determine_factors(scores),

            "factors": explain_profile(intake),
            "conclusions": generate_conclusions(scores),
            "recommendations": recommend_next_steps(scores),
        })

class IntakeView(APIView):

    def post(self, request):
        serializer = IntakeSerializer(data=request.data)

        if serializer.is_valid():
            intake = serializer.save()
            scores = calculate_profile(intake)
            ProfileScore.objects.create(
                intake=intake,
                jaw_score=scores["jaw_score"],
                neck_score=scores["neck_score"],
                stress_score=scores["stress_score"],
                sleep_score=scores["sleep_score"],
                somatosensory_score=scores["somatosensory_score"],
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
        intake = Intake.objects.get(id=intake_id)
        profile = intake.profile

        return Response({
            "jawScore": profile.jaw_score,
            "neckScore": profile.neck_score,
            "stressScore": profile.stress_score,
            "sleepScore": profile.sleep_score,
            "somatosensoryScore": profile.somatosensory_score,
            "topFactors": [
                {
                    "label": "Kaakbelasting",
                    "score": profile.jaw_score,
                },
                {
                    "label": "Nekbelasting",
                    "score": profile.neck_score,
                },
            ],
            "factors": [
                "Tinnitus verandert bij kaakbeweging",
                "Regelmatig klemmen",
                "Nekklachten aanwezig",
            ],
        })

class TinnitusProfileView(APIView):

    def get(self, request):

        profile = TinnitusProfile.objects.order_by(
            "-id"
        ).first()

        if not profile:

            return Response({
                "message": "Nog geen tinnitusprofiel beschikbaar."
            })

        return Response({

            "emotions":
                profile.emotions,

            "participation":
                profile.participation,

            "cognition":
                profile.cognition,

            "somatic":
                profile.somatic,

            "sleep":
                profile.sleep,

            "hyperacusis":
                profile.hyperacusis,

            "selection":
                profile.selection,
                "topFactors": determine_tinnitus_factors(
                profile
            ),

    "summary": generate_tinnitus_summary(
        profile
    ),
    "learningRoute": generate_learning_route(
        profile
    ),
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

class MechanismView(APIView):

    def get(self, request):

        profile = (
            TinnitusProfile.objects.last()
        )

        if not profile:

            return Response(
                [],
                status=200,
            )

        mechanisms = (
            MechanismCalculator.calculate(
                profile
            )
        )

        return Response(
            mechanisms
        )

class RouteView(APIView):

    def get(self, request):

        routes = (
            RouteModule.objects
            .filter(active=True)
            .order_by("module_number")
        )

        serializer = (
            RouteModuleSerializer(
                routes,
                many=True
            )
        )

        return Response(
            serializer.data
        )


class DossierView(APIView):

    def get(self, request):

        reflections = (
            Reflection.objects.all()
        )

        actions = (
            Action.objects.all()
        )

        questions = (
            Question.objects.all()
        )

        profile = (
            TinnitusProfile.objects.last()
        )

        mechanisms = []

        route = []

        if profile:

            mechanisms = (
                MechanismCalculator.calculate(
                    profile
                )
            )

            route = (
                RouteBuilder.build(
                    mechanisms
                )
            )

        return Response({

            "insights":
                ReflectionSerializer(
                    reflections,
                    many=True
                ).data,

            "actions":
                ActionSerializer(
                    actions,
                    many=True
                ).data,

            "questions":
                QuestionSerializer(
                    questions,
                    many=True
                ).data,

            "mechanisms":
                mechanisms,

            "route":
                route,

        })

class RouteView(APIView):

    def get(self, request):

        profile = (
            TinnitusProfile.objects.last()
        )

        if not profile:

            return Response([])

        mechanisms = (
            MechanismCalculator.calculate(
                profile
            )
        )

        route = (
            RouteBuilder.build(
                mechanisms
            )
        )

        return Response(route)