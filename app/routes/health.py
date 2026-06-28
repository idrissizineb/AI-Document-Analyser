from fastapi import APIRouter

router=APIRouter()

#health route
@router.get('/health')
def get_health():
    return{"status" : "healthy"}
