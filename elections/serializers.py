from rest_framework import serializers
from .models import Election, Candidate, Vote
from django.contrib.auth.models import User
from django.utils import timezone

class CandidateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Candidate
        fields = ['id', 'name']

class ElectionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Election
        fields = ['id', 'name', 'description', 'start_time', 'end_time', 'voting_start_time', 'voting_end_time']

class ElectionDetailSerializer(serializers.ModelSerializer):
    candidates = CandidateSerializer(many=True, read_only=True)
    class Meta:
        model = Election
        fields = ['id', 'name', 'description', 'start_time', 'end_time', 'voting_start_time', 'voting_end_time', 'candidates']

class VoteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Vote
        fields = ['election', 'candidate']
    def validate(self, data):
        user = self.context['request'].user
        election = data['election']
        if Vote.objects.filter(voter=user, election=election).exists():
            raise serializers.ValidationError('You have already voted in this election.')
        if not (election.start_time <= timezone.now() <= election.end_time):
            raise serializers.ValidationError('Election is not active.')
        # Enforce daily voting time window
        now_local = timezone.localtime(timezone.now())
        now_time = now_local.time()
        start_t = election.voting_start_time
        end_t = election.voting_end_time
        within_window = False
        if start_t <= end_t:
            within_window = (start_t <= now_time <= end_t)
        else:
            # Window crosses midnight (e.g., 22:00 - 02:00)
            within_window = (now_time >= start_t or now_time <= end_t)
        if not within_window:
            raise serializers.ValidationError('Voting is closed at this time of day.')
        return data
    def create(self, validated_data):
        return Vote.objects.create(**validated_data)

class MyVoteSerializer(serializers.ModelSerializer):
    election = ElectionSerializer()
    candidate = CandidateSerializer()
    class Meta:
        model = Vote
        fields = ['election', 'candidate', 'timestamp']

class ResultSerializer(serializers.ModelSerializer):
    candidates = serializers.SerializerMethodField()
    class Meta:
        model = Election
        fields = ['id', 'name', 'candidates']
    def get_candidates(self, obj):
        results = []
        for candidate in obj.candidates.all():
            count = Vote.objects.filter(election=obj, candidate=candidate).count()
            results.append({'id': candidate.id, 'name': candidate.name, 'votes': count})
        return results