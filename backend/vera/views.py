import os
from django.utils import timezone
from datetime import timedelta
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from .models import Briefing
from .agent import app as agent_app

class GenerateBriefingView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        user = request.user
        
        # Check 24h limit
        last_briefing = Briefing.objects.filter(user=user).order_by('-created_at').first()
        if last_briefing:
            time_since = timezone.now() - last_briefing.created_at
            if time_since < timedelta(hours=24):
                return Response(
                    {"error": f"You can only generate one briefing every 24 hours. Try again in {timedelta(hours=24) - time_since}."},
                    status=status.HTTP_429_TOO_MANY_REQUESTS
                )

        topics = request.data.get('topics', [])
        if not topics:
            return Response({"error": "Topics are required."}, status=status.HTTP_400_BAD_REQUEST)

        # Run the agent
        # Note: In production, this should be async (Celery/background task)
        # For MVP, we run it synchronously as requested.
        try:
            initial_state = {"topics": topics}
            # We need to pass the config if we want to use specific thread_id or similar, 
            # but for a simple invoke it's fine.
            result = agent_app.invoke(initial_state)
            
            # Save to DB
            briefing = Briefing.objects.create(
                user=user,
                audio_url=result.get("audio_url", ""),
                citations=result.get("citations", [])
            )

            return Response({
                "audio_url": briefing.audio_url,
                "citations": briefing.citations,
                "created_at": briefing.created_at
            }, status=status.HTTP_201_CREATED)

        except Exception as e:
            # Log the error
            print(f"Error generating briefing: {e}")
            return Response({"error": "Failed to generate briefing."}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
