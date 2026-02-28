from typing import Optional, Generic, TypeVar
from pydantic import BaseModel

T = TypeVar("T")


class ResponseSchema(BaseModel, Generic[T]):
    """Generic response schema"""

    success: bool = True
    message: Optional[str] = None
    data: Optional[T] = None


class ErrorResponse(BaseModel):
    """Error response schema"""

    success: bool = False
    message: str
    detail: Optional[str] = None


class PaginationParams(BaseModel):
    """Pagination parameters"""

    page: int = 1
    page_size: int = 10
    skip: int = 0

    def __init__(self, page: int = 1, page_size: int = 10):
        skip = (page - 1) * page_size
        super().__init__(page=page, page_size=page_size, skip=skip)


class PaginatedResponse(BaseModel, Generic[T]):
    """Paginated response schema"""

    items: list[T]
    total: int
    page: int
    page_size: int
    total_pages: int
