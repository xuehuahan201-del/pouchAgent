from fastapi import APIRouter

from app.api.v1 import admin_users, auth, books, categories, merchants, transactions

api_router = APIRouter()
api_router.include_router(auth.router)
api_router.include_router(books.router)
api_router.include_router(categories.router)
api_router.include_router(merchants.router)
api_router.include_router(transactions.router)
api_router.include_router(admin_users.router)
