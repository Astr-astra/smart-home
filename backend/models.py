from pydantic import BaseModel


class Device(BaseModel):
    id: int
    name: str
    room: str
    type: str
    status: str
