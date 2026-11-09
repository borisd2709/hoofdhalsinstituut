from django.contrib import admin

# Register your models here.


from django.contrib import admin

from .models import (
    Reflection,
    Action,
    Question,
    Mechanism,
    RouteModule,
)

admin.site.register(Reflection)
admin.site.register(Action)
admin.site.register(Question)
admin.site.register(Mechanism)
admin.site.register(RouteModule)