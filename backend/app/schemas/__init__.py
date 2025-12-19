from app.schemas.client import Client, ClientCreate, ClientUpdate
from app.schemas.chat import ChatMessage, ChatMessageCreate
from app.schemas.task import Task, TaskCreate, TaskUpdate
from app.schemas.property import Property, PropertyCreate, PropertyUpdate
from app.schemas.user import User, UserCreate, UserUpdate
from app.schemas.appointment import Appointment, AppointmentCreate, AppointmentUpdate
from app.schemas.funnel import Funnel, FunnelCreate, FunnelStage, FunnelStageCreate

__all__ = [
    "Client", "ClientCreate", "ClientUpdate",
    "ChatMessage", "ChatMessageCreate",
    "Task", "TaskCreate", "TaskUpdate",
    "Property", "PropertyCreate", "PropertyUpdate",
    "User", "UserCreate", "UserUpdate",
    "Appointment", "AppointmentCreate", "AppointmentUpdate",
    "Funnel", "FunnelCreate", "FunnelStage", "FunnelStageCreate",
]



