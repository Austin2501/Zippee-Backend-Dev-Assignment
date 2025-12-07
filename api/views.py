from rest_framework import viewsets, status, filters
from rest_framework.decorators import api_view, action, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework_simplejwt.tokens import RefreshToken
from django_filters.rest_framework import DjangoFilterBackend

from .models import Task, User
from .serializers import (
    TaskSerializer,
    TaskCreateUpdateSerializer,
    UserRegistrationSerializer,
    UserSerializer
)
from .permissions import IsOwnerOrAdmin


@api_view(['GET', 'OPTIONS'])
@permission_classes([AllowAny])
def api_root(request):
    """
    Public API root endpoint providing API information and available endpoints.
    This endpoint is publicly accessible for API discoverability.
    """
    base_url = request.build_absolute_uri('/api/').rstrip('/')

    return Response({
        'message': 'Task Manager API',
        'version': '1.0.0',
        'documentation': f'{base_url}/docs/',
        'schema': f'{base_url}/schema/',
        'endpoints': {
            'health': f'{base_url}/health/',
            'authentication': {
                'register': f'{base_url}/auth/register/',
                'login': f'{base_url}/auth/login/',
                'refresh': f'{base_url}/auth/refresh/',
            },
            'tasks': {
                'list_create': f'{base_url}/tasks/',
                'detail': f'{base_url}/tasks/{{id}}/',
                'note': 'Requires authentication',
                'query_parameters': {
                    'filtering': '?completed=true|false',
                    'search': '?search=keyword',
                    'ordering': '?ordering=field|-field (e.g., -created_at for desc)',
                    'pagination': '?page=1&page_size=20'
                }
            },
        },
        'authentication': {
            'type': 'JWT Bearer Token',
            'header': 'Authorization: Bearer <token>',
            'note': 'Most endpoints require authentication. Register or login to obtain tokens.'
        }
    }, status=status.HTTP_200_OK)


@api_view(['GET'])
@permission_classes([AllowAny])
def health_check(request):
    return Response({
        'status': 'healthy',
        'message': 'Django API is running successfully!'
    }, status=status.HTTP_200_OK)


class UserRegistrationViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserRegistrationSerializer
    permission_classes = [AllowAny]

    @action(detail=False, methods=['post'], permission_classes=[AllowAny])
    def register(self, request):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()

        refresh = RefreshToken.for_user(user)
        return Response({
            'user': UserSerializer(user).data,
            'refresh': str(refresh),
            'access': str(refresh.access_token),
        }, status=status.HTTP_201_CREATED)


class TaskViewSet(viewsets.ModelViewSet):
    serializer_class = TaskSerializer
    permission_classes = [IsAuthenticated, IsOwnerOrAdmin]
    filter_backends = [DjangoFilterBackend,
                       filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['completed']
    search_fields = ['title', 'description']
    ordering_fields = ['created_at', 'updated_at', 'title']
    ordering = ['-created_at']

    def get_queryset(self):
        user = self.request.user
        if user.is_admin:
            return Task.objects.all()
        return Task.objects.filter(owner=user)

    def get_serializer_class(self):
        if self.action in ['create', 'update', 'partial_update']:
            return TaskCreateUpdateSerializer
        return TaskSerializer

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)
