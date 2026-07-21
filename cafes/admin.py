from django.contrib import admin
from .models import Cafe
from .models import Barrio
from .models import Reviewer
from .models import Review

admin.site.register(Cafe)
admin.site.register(Barrio)
admin.site.register(Reviewer)
admin.site.register(Review)