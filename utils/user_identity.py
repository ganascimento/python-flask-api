from fastapi import Request
from utils.auth_utils import decode_token

def get_user_id(request: Request) -> int:
    auth_header = request.headers.get('Authorization')
    user_id = None
    if auth_header:
        token = auth_header.split(' ')[1]
        payload = decode_token(token)
        if payload and 'user_id' in payload:
            user_id = payload['user_id']
            
    if not user_id:
        raise Exception('Invalid user!')
    
    return user_id