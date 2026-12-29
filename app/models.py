
from typing import Literal

from pydantic import BaseModel, Field, HttpUrl, field_validator, model_validator


class Evidence(BaseModel):
    """Source supporting an extracted claim."""

    url: HttpUrl
    excerpt: str = Field(min_length=1)


class Overview(BaseModel):
    """Two-sentence company overview."""

    value: str
    status: Literal["supported", "inferred", "not_found", "source_unavailable"]
    evidence: list[Evidence] = Field(default_factory=list)

    @model_validator(mode="after")
    def validate_evidence(self):
        if self.status == "supported" and not self.evidence:
            raise ValueError("Supported overview must have evidence")
        return self


class Audience(BaseModel):
    """Company's target audience or ideal customer profile."""

    value: str
    status: Literal["supported", "inferred", "not_found", "source_unavailable"]
    evidence: list[Evidence] = Field(default_factory=list)

    @model_validator(mode="after")
    def validate_evidence(self):
        if self.status == "supported" and not self.evidence:
            raise ValueError("Supported audience must have evidence")
        return self


class ContactEmail(BaseModel):
    """Public company contact email."""

    email: str
    status: Literal["supported", "not_found", "source_unavailable"]
    evidence: list[Evidence] = Field(default_factory=list)

    @field_validator("email")
    @classmethod
    def validate_email(cls, value):
        import re

        if not re.fullmatch(
            r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
            value
        ):
            raise ValueError("Invalid email address")

        return value.lower()


class Person(BaseModel):
    """A leadership person affiliated with the target company."""

    name: str
    role: str
    linkedin_url: HttpUrl | None = None
    evidence: list[Evidence] = Field(default_factory=list)


class Leadership(BaseModel):
    """Leadership research results."""

    people: list[Person] = Field(default_factory=list)
    status: Literal["supported", "not_found", "source_unavailable"]


class CompanyReport(BaseModel):
    """Complete structured AQVERIS company research report."""

    company_name: str
    domain: str

    overview: Overview
    audience: Audience
    contact_emails: list[ContactEmail] = Field(default_factory=list)
    leadership: Leadership

    confidence_score: float = Field(ge=0.0, le=1.0)
