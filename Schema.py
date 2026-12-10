from typing import Optional

from pydantic import BaseModel, EmailStr, Field

class EmployeeCreate(BaseModel):

    name: str = Field(min_length=2, max_length=100)

    email: EmailStr

    department: Optional[str] = None


