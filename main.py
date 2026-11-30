from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional

app = FastAPI(
    title="Routes API",
    description="REST API для управления списком маршрутов",
    version="1.0.0",
    openapi_url="/api-docs",
)

# Модели данных
class Route(BaseModel):
    id: int
    name: str
    path: str
    description: Optional[str] = None

class RouteCreate(BaseModel):
    name: str
    path: str
    description: Optional[str] = None

class RouteUpdate(BaseModel):
    name: Optional[str] = None
    path: Optional[str] = None
    description: Optional[str] = None

# В-memory хранение
routes_db = []
current_id = 0

# Эндпоинты
@app.get("/api/v1/routes", response_model=List[Route], tags=["routes"])
async def get_routes():
    """Получить список всех маршрутов"""
    return routes_db

@app.get("/api/v1/routes/{route_id}", response_model=Route, tags=["routes"])
async def get_route(route_id: int):
    """Получить маршрут по ID"""
    for route in routes_db:
        if route.id == route_id:
            return route
    raise HTTPException(status_code=404, detail="Route not found")

@app.post("/api/v1/routes", response_model=Route, status_code=201, tags=["routes"])
async def create_route(route: RouteCreate):
    """Создать новый маршрут"""
    global current_id
    current_id += 1
    new_route = Route(id=current_id, name=route.name, path=route.path, description=route.description)
    routes_db.append(new_route)
    return new_route

@app.delete("/api/v1/routes/{route_id}", tags=["routes"])
async def delete_route(route_id: int):
    """Удалить маршрут по ID"""
    global routes_db
    for i, route in enumerate(routes_db):
        if route.id == route_id:
            routes_db = routes_db[:i] + routes_db[i+1:]
            return {"message": "Route deleted"}
    raise HTTPException(status_code=404, detail="Route not found")