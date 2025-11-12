from django.conf import settings
from django.http import JsonResponse
from django.views.generic import TemplateView, View


class PlaygroundView(TemplateView):
    template_name = "qawafi_playground/index.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["analyzer_available"] = getattr(settings, "BAITS_ANALYZER", None) is not None
        context["example_bait"] = """يا ليلُ الصَّبرُ على طُولِ المَدى\nما زالَ القلبُ لِذِكرى المَنْزِلِ"""
        return context


class AnalyzerStatusView(View):
    def get(self, request, *args, **kwargs):
        ready = getattr(settings, "BAITS_ANALYZER", None) is not None
        return JsonResponse({"analyzer_ready": ready})
