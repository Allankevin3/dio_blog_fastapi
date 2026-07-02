from fastapi import APIRouter

from schemas.auth import LoginIn
from security import sign_jwt
from views.auth import LoginOut

router = APIRouter(prefix="/auth", tags=["auth"])

@router.post("/login", response_model=LoginOut)
async def login(data: LoginIn):
    #aqui é onde a lógica de autenticação deve ser implementada, ou seja, verificar se o usuário existe no banco de dados e se a senha está correta, mas para fins de exemplo, vamos assumir que o login é sempre bem sucedido
    return sign_jwt(user_id=data.user_id) #aqui é onde o token JWT é gerado, user_id é o id do usuário que está logando, mas para fins de exemplo, vamos assumir que o id do usuário é sempre 1
