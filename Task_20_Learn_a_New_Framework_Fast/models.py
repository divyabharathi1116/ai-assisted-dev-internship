"""Pydantic models for the Student Resource API."""

from pydantic import BaseModel, Field, field_validator


class ResourceBase(BaseModel):
    """Shared validated fields for creating or updating a student resource."""

    title: str = Field(..., min_length=1, max_length=120, description="Resource title")
    subject: str = Field(..., min_length=1, max_length=60, description="Academic subject")
    description: str = Field(
        ..., min_length=1, max_length=500, description="Short resource summary"
    )
    resource_type: str = Field(
        ...,
        min_length=1,
        max_length=40,
        description="Format such as Guide, Video, Exercise, or Cheatsheet",
    )

    @field_validator("title", "subject", "description", "resource_type")
    @classmethod
    def must_not_be_blank(cls, value: str) -> str:
        """Reject whitespace-only strings and normalize outer spaces."""
        cleaned = value.strip()
        if not cleaned:
            raise ValueError("Field cannot be empty or whitespace only.")
        return cleaned


class ResourceCreate(ResourceBase):
    """Schema used when adding a new student resource."""


class ResourceUpdate(ResourceBase):
    """Schema used when updating an existing student resource."""


class Resource(ResourceBase):
    """Complete resource schema returned by the API, including its ID."""

    id: int
