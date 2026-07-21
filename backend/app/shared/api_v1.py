from fastapi import APIRouter

router = APIRouter(prefix="/api/v1", tags=["api"])


@router.get("")
def api_root() -> dict[str, str]:
    return {
        "name": "Iron & Building Materials ERP API",
        "version": "v1",
        "status": "ok",
    }
