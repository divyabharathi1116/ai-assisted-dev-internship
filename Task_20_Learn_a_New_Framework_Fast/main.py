"""Student Resource API built with FastAPI and Pydantic."""

from fastapi import FastAPI, HTTPException, status

from models import Resource, ResourceCreate, ResourceUpdate

app = FastAPI(
    title="Student Resource API",
    description="Beginner-friendly FastAPI CRUD API for fictional student study resources.",
    version="1.0.0",
)


def get_initial_resources() -> dict[int, Resource]:
    """Return fictional initial study resources keyed by ID."""
    return {
        1: Resource(
            id=1,
            title="Python Functions and Loops Guide",
            subject="Python",
            description="Beginner notes covering functions, loops, and docstrings.",
            resource_type="Guide",
        ),
        2: Resource(
            id=2,
            title="SQLite Joins Practice Sheet",
            subject="Databases",
            description="Hands-on exercises for INNER JOIN and GROUP BY queries.",
            resource_type="Exercise",
        ),
    }


resources_db: dict[int, Resource] = get_initial_resources()
next_resource_id: int = 3


def reset_database() -> None:
    """Reset in-memory storage to initial fictional sample data (used by tests)."""
    global next_resource_id
    resources_db.clear()
    resources_db.update(get_initial_resources())
    next_resource_id = 3


@app.get("/", status_code=status.HTTP_200_OK)
def read_root():
    """Home/root endpoint returning API overview and documentation path."""
    return {
        "message": "Welcome to the Student Resource API!",
        "docs_url": "/docs",
        "total_resources": len(resources_db),
    }


@app.get("/resources", response_model=list[Resource], status_code=status.HTTP_200_OK)
def list_resources():
    """Return all fictional student resources."""
    return list(resources_db.values())


@app.get("/resources/{resource_id}", response_model=Resource, status_code=status.HTTP_200_OK)
def get_resource(resource_id: int):
    """Return one student resource by ID, or 404 if not found."""
    resource = resources_db.get(resource_id)
    if resource is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Resource with ID {resource_id} was not found.",
        )
    return resource


@app.post("/resources", response_model=Resource, status_code=status.HTTP_201_CREATED)
def create_resource(payload: ResourceCreate):
    """Validate and add a new student resource."""
    global next_resource_id

    for existing in resources_db.values():
        if existing.title.lower() == payload.title.lower():
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail=f"A resource titled '{payload.title}' already exists.",
            )

    new_resource = Resource(id=next_resource_id, **payload.model_dump())
    resources_db[next_resource_id] = new_resource
    next_resource_id += 1
    return new_resource


@app.put("/resources/{resource_id}", response_model=Resource, status_code=status.HTTP_200_OK)
def update_resource(resource_id: int, payload: ResourceUpdate):
    """Update an existing student resource by ID."""
    if resource_id not in resources_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Resource with ID {resource_id} was not found.",
        )

    for existing_id, existing in resources_db.items():
        if existing_id != resource_id and existing.title.lower() == payload.title.lower():
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail=f"Another resource titled '{payload.title}' already exists.",
            )

    updated = Resource(id=resource_id, **payload.model_dump())
    resources_db[resource_id] = updated
    return updated


@app.delete("/resources/{resource_id}", status_code=status.HTTP_200_OK)
def delete_resource(resource_id: int):
    """Delete an existing student resource by ID."""
    deleted = resources_db.pop(resource_id, None)
    if deleted is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Resource with ID {resource_id} was not found.",
        )
    return {"message": f"Resource {resource_id} deleted successfully."}
