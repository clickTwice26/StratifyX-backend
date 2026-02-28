from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_db
from app.db.redis import redis_client

router = APIRouter()


@router.get("/")
async def health_check():
    """Basic health check"""
    return {"status": "healthy", "service": "api"}


@router.get("/db")
async def health_check_db(db: AsyncSession = Depends(get_db)):
    """Database health check"""
    try:
        await db.execute("SELECT 1")
        return {"status": "healthy", "service": "database"}
    except Exception as e:
        return {"status": "unhealthy", "service": "database", "error": str(e)}


@router.get("/redis")
async def health_check_redis():
    """Redis health check"""
    try:
        await redis_client.set("health_check", "ok", expire=10)
        value = await redis_client.get("health_check")
        if value == "ok":
            return {"status": "healthy", "service": "redis"}
        return {"status": "unhealthy", "service": "redis"}
    except Exception as e:
        return {"status": "unhealthy", "service": "redis", "error": str(e)}
