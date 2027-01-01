from fastapi import APIRouter, Depends

from app.core.dependencies import require_admin
from app.models.user import User


router = APIRouter(
    prefix="/admin",
    tags=["Admin"]
)


@router.get("/dashboard")
def admin_dashboard(
    current_user: User = Depends(require_admin)
):

    return {
        "message": "Welcome to ForensiX Admin Dashboard",
        "admin_id": current_user.id,
        "admin_name": current_user.full_name,
        "admin_email": current_user.email,
        "role": current_user.role,
        "access": "Authorized"
    }