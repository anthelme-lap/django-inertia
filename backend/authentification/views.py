import json
import logging
from django.shortcuts import redirect
from inertia import render as inertia_render
from django.contrib.auth import authenticate, logout, login as auth_login

logger = logging.getLogger(__name__)

def login(request):
    if request.method == 'GET' and request.user.is_authenticated:
        return redirect('/')
    
    if request.method == 'POST':
        errors = {}
        data = json.loads(request.body)
        username = data.get('username')
        password = data.get('password')

        if not username:
            errors['username'] = "Nom d'utilisateur requis."
        if not password:
            errors['password'] = "Mot de passe requis."
        
        if not errors:
            user = authenticate(request, username=username, password=password)

            if user is not None:
                auth_login(request, user)
                logger.info(f"Utilisateur {username} connecté avec succès.")
                return redirect('/')
            else:
                logger.warning(f"Échec de la connexion pour l'utilisateur {username}.")
                errors['__all__'] = "Mauvais identifiant ou mot de passe."

        return inertia_render(request, 'Login', {'errors': errors, 'form': {'username': username}})

    # GET
    return inertia_render(request, 'Login', {'form': {}, 'errors': {}})


def admin_logout(request):
    logout(request)
    logger.info(f"Utilisateur {request.user.username} déconnecté avec succès.")
    return redirect('/')
