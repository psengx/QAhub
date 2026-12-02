from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field


class User(BaseModel):
    """Модель пользователя"""

    model_config = ConfigDict(extra="forbid")

    id: int
    username: str
    firstName: str
    lastName: str
    email: str
    password: str
    phone: str
    userStatus: int = 0

class Order(BaseModel):
    """Модель заказа"""

    model_config = ConfigDict(extra="forbid")

    id: int
    petId: int
    quantity: int = Field(gt=0)
    shipDate: datetime
    status: str
    complete: bool = False
