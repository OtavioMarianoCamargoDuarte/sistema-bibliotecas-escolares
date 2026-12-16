
from fastapi import FastAPI

from src.routers import acervo

# Criação da aplicação
app = FastAPI(
    title="Sistema de Gestão de Bibliotecas Escolares",
    description="API para gerenciamento de bibliotecas escolares.",
    version="0.1.0"
)

# Registro dos módulos
app.include_router(acervo.router)


@app.get("/")
def inicio():
    return {
        "mensagem": "Sistema de Gestão de Bibliotecas Escolares",
        "status": "online"
    }
