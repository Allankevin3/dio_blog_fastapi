from fastapi import Depends, status, APIRouter
from datetime import datetime, UTC
from security import login_required
from schemas.post import PostIn, PostUpdate
from views.post import PostOut
from models.post import posts
from database import database, metadata, engine
from services.post import PostService

router = APIRouter(prefix="/posts", dependencies=[Depends(login_required)]) #router é uma forma de organizar as rotas, ou seja, podemos criar um arquivo para cada recurso e importar o router para o main.py
service = PostService()

@router.get("/", response_model=list[PostOut]) #Get é o método HTTP para ler um recurso, response_model é o modelo de resposta para validar a resposta da API
async def read_posts(published: bool, limit: int, skip: int = 0): #published é um parâmetro de consulta para filtrar os posts publicados, limit é um parâmetro de consulta para limitar o número de posts retornados, skip é um parâmetro de consulta para pular um número de posts
    return await service.read_all(published=published, limit=limit, skip=skip)

@router.post("/", status_code=status.HTTP_201_CREATED, response_model=PostOut) #post é o método HTTP para criar um recurso, status_code é o código de status HTTP para indicar que o recurso foi criado, response_model é o modelo de resposta para validar a resposta da API
async def create_post(post: PostIn):
    return {**post.model_dump(), "id": await service.create(post)} #model_dump é o método para converter o modelo de dados em um dicionário, id é o campo do post criado no banco de dados

@router.get("/{id}", response_model=PostOut) #Get é o método HTTP para ler um recurso, response_model é o modelo de resposta para validar a resposta da API
async def read_post(id: int):
    return await service.read(id)

@router.patch("/{id}", response_model=PostOut) #patch é o método HTTP para atualizar um recurso, response_model é o modelo de resposta para validar a resposta da API
async def update_post(id: int, post: PostUpdate):
    return await service.update(id=id, post=post)

@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT, response_model=None) #delete é o método HTTP para deletar um recurso, status_code é o código de status HTTP para indicar que o recurso foi deletado
async def delete_post(id: int):
    await service.delete(id)

    

