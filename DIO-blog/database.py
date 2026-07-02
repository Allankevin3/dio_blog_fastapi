import sqlalchemy as sa
import databases




DATABASE_URL = "sqlite:///./blog.db"

database = databases.Database(DATABASE_URL) #database é a conexão com o banco de dados, ou seja, é a forma de acessar o banco de dados
metadata = sa.MetaData() #metadata é a forma de criar as tabelas no banco de dados, ou seja, é a forma de criar as tabelas no banco de dados, ou seja, é a forma de criar as tabelas no banco de dados
engine = sa.create_engine(DATABASE_URL, connect_args={"check_same_thread": False}) #engine é a forma de criar a conexão com o banco de dados, ou seja, é a forma de criar a conexão com o banco de dados, ou seja, é a forma de criar a conexão com o banco de dados, connect_args é um dicionário que é passado para o driver do banco de dados, check_same_thread é uma opção do driver do SQLite que permite que a conexão seja compartilhada entre threads, ou seja, permite que a conexão seja compartilhada entre threads, ou seja, permite que a conexão seja compartilhada entre threads
