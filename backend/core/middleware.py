from inertia import share
from config.settings import DEBUG

class InertiaShareMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        # Partager les données auth sur chaque requête
        share(request, auth=self.get_auth_data(request))
        return self.get_response(request)
    
    def get_auth_data(self, request):
        user = request.user
        if user.is_authenticated:
            return {
                "DEBUG": DEBUG,
                'user': {
                    'id': user.id,
                    'username': user.username,
                    'email': user.email,
                    'is_superuser': user.is_superuser,
                }
            }
        return {'user': None}