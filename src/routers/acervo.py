from fastapi import APIRouter

router = APIRouter(
    prefix="/acervo",
    tags=["Acervo"]
)


@router.get("/")
def listar_acervo():
    return {
        "mensagem": "Módulo de acervo funcionando!",
        "livros": []
    }