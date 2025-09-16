from django.urls import path
from .views import ElectionListView, ElectionDetailView, VoteView, MyVotesView, ResultsView

urlpatterns = [
    path('elections/', ElectionListView.as_view(), name='election-list'),
    path('elections/<int:pk>/', ElectionDetailView.as_view(), name='election-detail'),
    path('vote/', VoteView.as_view(), name='vote'),
    path('my-votes/', MyVotesView.as_view(), name='my-votes'),
    path('results/<int:election_id>/', ResultsView.as_view(), name='results'),
]