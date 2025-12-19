from app.database import engine, Base
from app.models import (
    User, Client, Property, Appointment, Task, 
    Notification, AuditLog, Workflow, WorkflowExecution, 
    Tag, MessageTemplate, Payment, Expense, Funnel, 
    FunnelStage, Note, ChatMessage
)
from sqlalchemy.orm import Session
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def init_db():
    print("Creating tables...")
    Base.metadata.create_all(bind=engine)
    
    db = Session(bind=engine)
    
    # Create default admin user
    admin_email = "admin@yave.com"
    admin = db.query(User).filter(User.correo == admin_email).first()
    if not admin:
        print("Creating default admin user...")
        admin = User(
            nombre="Administrador",
            correo=admin_email,
            rol="admin",
            password_hash=pwd_context.hash("admin123"),
            activo=True,
            disponible=True
        )
        db.add(admin)
        db.commit()
        print(f"Admin user created: {admin_email} / admin123")
    else:
        print("Admin user already exists.")
    
    db.close()
    print("Database initialization complete.")

if __name__ == "__main__":
    init_db()
