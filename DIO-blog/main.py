from fastapi import FastAPI

from controllers import post, auth
from database import database, metadata, engine
from contextlib import asynccontextmanager


    

@asynccontextmanager
async def lifespan(app: FastAPI): #lifespan é uma função que é executada quando a aplicação é iniciada e quando a aplicação é finalizada, ou seja, é uma função que é executada antes de qualquer rota ser executada e depois de todas as rotas serem executadas
    from models.post import posts
    await database.connect()
    metadata.create_all(engine)
    yield
    await database.disconnect()
    

app = FastAPI(lifespan=lifespan)
app.include_router(auth.router) #esta linha é para incluir as rotas da autenticação no main.py
app.include_router(post.router) #esta linha é para incluir as rotas do post no main.py



