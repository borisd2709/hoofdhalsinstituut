from django.urls import path

from .views import DashboardView, DossierView, RouteView, TinnitusProfileView, Vragenlijst1View, ReflectionView, ActionView, MechanismView, RouteView, DossierView
from .views import IntakeView

urlpatterns = [
    path(
        "dashboard/",
        DashboardView.as_view(),
        name="dashboard"
    ),
    path(
        "intake/",
                IntakeView.as_view(),
                name="intake"
    ),
    path(
    "tinnitus-profile/",
    TinnitusProfileView.as_view(),
    name="tinnitus-profile",
),
path(
        "vragenlijst1/",
        Vragenlijst1View.as_view(),
        name="vragenlijst1",
    ),
    path(
    "reflections/",
    ReflectionView.as_view(),
    name="reflections",
),
path(
    "mechanisms/",
    MechanismView.as_view(),
),

path(
    "route/",
    RouteView.as_view(),
    name="route",
),

path(
    "dossier/",
    DossierView.as_view(),
),
]

path(
    "actions/",
    ActionView.as_view(),
    name="actions",
),




        