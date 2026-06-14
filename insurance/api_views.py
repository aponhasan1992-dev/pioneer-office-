from rest_framework import viewsets
from .models import FirePolicy , MarineCoverNote , FireEndorsement
from .serializers import FirePolicySerializer, MarineCoverNoteSerializer, FireEndorsementSerializer

class FirePolicyViewSet(viewsets.ModelViewSet):
    queryset = FirePolicy.objects.all().order_by("-id")
    serializer_class = FirePolicySerializer



class MarineCoverNoteViewSet(viewsets.ModelViewSet):
        queryset = MarineCoverNote.objects.all().order_by("-id")
        serializer_class = MarineCoverNoteSerializer



class FireEndorsementViewSet(viewsets.ModelViewSet):
    queryset = FireEndorsement.objects.all().order_by("-id")
    serializer_class = FireEndorsementSerializer