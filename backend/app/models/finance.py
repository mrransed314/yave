"""
Modelos de Finanzas
"""
from sqlalchemy import Column, Integer, String, Boolean, DateTime, Float, ForeignKey, JSON
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database import Base

class Payment(Base):
    __tablename__ = "payments"
    
    id = Column(Integer, primary_key=True, index=True)
    cliente_id = Column(Integer, ForeignKey("clients.id"))
    propiedad_id = Column(Integer, ForeignKey("properties.id"))
    monto = Column(Float, nullable=False)
    tipo = Column(String)  # venta, arriendo, comision
    metodo_pago = Column(String)  # efectivo, transferencia, cheque, etc.
    fecha_pago = Column(DateTime, nullable=False)
    descripcion = Column(String)
    metadata_json = Column(JSON)
    fecha_creacion = Column(DateTime, default=datetime.utcnow)
    
    # Relación
    client = relationship("Client", backref="payments")

class Expense(Base):
    __tablename__ = "expenses"
    
    id = Column(Integer, primary_key=True, index=True)
    concepto = Column(String, nullable=False)
    monto = Column(Float, nullable=False)
    categoria = Column(String)  # marketing, operativo, mantenimiento, etc.
    fecha_gasto = Column(DateTime, nullable=False)
    descripcion = Column(String)
    metadata_json = Column(JSON)
    fecha_creacion = Column(DateTime, default=datetime.utcnow)
    creado_por = Column(Integer, ForeignKey("users.id"))

