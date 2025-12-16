import secrets
from django.core.cache import cache

def generate_token(user_id):
  
    token = secrets.token_urlsafe(32)
    cache.set(token, user_id, timeout=3600)  
    return token

def verify_token(token):

    return cache.get(token)