from rest_framework import generics, permissions, status
from rest_framework.response import Response
from .models import Election, Candidate, Vote
from django.contrib.auth.models import User
from .serializers import ElectionSerializer, ElectionDetailSerializer, VoteSerializer, MyVoteSerializer, ResultSerializer
from rest_framework.views import APIView
from rest_framework.exceptions import ValidationError
from django.utils import timezone

class ElectionListView(generics.ListAPIView):
    queryset = Election.objects.all()
    serializer_class = ElectionSerializer
    permission_classes = [permissions.AllowAny]

class ElectionDetailView(generics.RetrieveAPIView):
    queryset = Election.objects.all()
    serializer_class = ElectionDetailSerializer
    permission_classes = [permissions.AllowAny]

class VoteView(APIView):
    permission_classes = [permissions.IsAuthenticated]
    def post(self, request):
        serializer = VoteSerializer(data=request.data, context={'request': request})
        serializer.is_valid(raise_exception=True)
        serializer.save(voter=request.user)
        return Response({'detail': 'Vote cast successfully.'}, status=status.HTTP_201_CREATED)

class MyVotesView(generics.ListAPIView):
    serializer_class = MyVoteSerializer
    permission_classes = [permissions.IsAuthenticated]
    def get_queryset(self):
        return Vote.objects.filter(voter=self.request.user)

class ResultsView(APIView):
    permission_classes = [permissions.AllowAny]
    def get(self, request, election_id):
        try:
            election = Election.objects.get(pk=election_id)
        except Election.DoesNotExist:
            return Response({'detail': 'Election not found.'}, status=404)
        if timezone.now() < election.end_time:
            return Response({'detail': 'Results are locked until the election ends.'}, status=403)
        serializer = ResultSerializer(election)
        return Response(serializer.data)
