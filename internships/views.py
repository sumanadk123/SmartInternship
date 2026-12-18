
from rest_framework import generics

from .models import InternshipRequest
from .serializers import InternshipRequestSerializer

class InternshipRequestListCreateView(generics.ListCreateAPIView):

    serializer_class = InternshipRequestSerializer

    def get_queryset(self):

        queryset = InternshipRequest.objects.all()

        status_filter = self.request.query_params.get('status')

        if status_filter:
            queryset = queryset.filter(
                status__iexact=status_filter
            )

        return queryset

    def perform_create(self, serializer):
        serializer.save(student=self.request.user)

class InternshipRequestDetailView(generics.RetrieveUpdateDestroyAPIView):

    queryset = InternshipRequest.objects.all()
    serializer_class = InternshipRequestSerializer
