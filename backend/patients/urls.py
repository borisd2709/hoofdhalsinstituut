from django.urls import path

from .views import (
    BrainTrainingPlanView,
    DashboardView,
    IntakeView,
    TinnitusProfileView,
    Vragenlijst1View,
    ReflectionView,
    ActionView,
    ActionDetailView,
    MechanismView,
    RouteView,
    DossierView,
    IntentionPlanView,
)


urlpatterns = [

    # Dashboard
    path(
        "dashboard/",
        DashboardView.as_view(),
        name="dashboard",
    ),

    # Intake
    path(
        "intake/",
        IntakeView.as_view(),
        name="intake",
    ),

    # Tinnitusprofiel
    path(
        "tinnitus-profile/",
        TinnitusProfileView.as_view(),
        name="tinnitus-profile",
    ),

    # Tinnitus Questionnaire
    path(
        "vragenlijst1/",
        Vragenlijst1View.as_view(),
        name="vragenlijst1",
    ),

    # Reflecties
    path(
        "reflections/",
        ReflectionView.as_view(),
        name="reflections",
    ),

    # Acties ophalen en opslaan
    path(
        "actions/",
        ActionView.as_view(),
        name="actions",
    ),

    # Acties afvinken en opnieuw openen
    path(
        "actions/<int:action_id>/",
        ActionDetailView.as_view(),
        name="action-detail",
    ),

    # Mechanismen
    path(
        "mechanisms/",
        MechanismView.as_view(),
        name="mechanisms",
    ),

    # Ontwikkelroute
    path(
        "route/",
        RouteView.as_view(),
        name="route",
    ),

    # Mijn Dossier
    path(
        "dossier/",
        DossierView.as_view(),
        name="dossier",
    ),

    # Intentioneel leven
    path(
        "intention-plan/",
        IntentionPlanView.as_view(),
        name="intention-plan",
    ),

    path(
    "brain-training-plan/",
    BrainTrainingPlanView.as_view(),
    name="brain-training-plan",
),

]