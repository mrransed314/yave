from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import datetime, timedelta
from app.database import get_db
from app.models.finance import Payment, Expense
from app.schemas.finance import (
    Payment as PaymentSchema,
    PaymentCreate,
    PaymentUpdate,
    Expense as ExpenseSchema,
    ExpenseCreate,
    ExpenseUpdate
)
from app.api.auth import get_current_user
from app.models.user import User

router = APIRouter()

# ========== PAYMENTS ==========

@router.get("/payments", response_model=List[PaymentSchema])
def get_payments(
    cliente_id: Optional[int] = None,
    propiedad_id: Optional[int] = None,
    fecha_inicio: Optional[datetime] = None,
    fecha_fin: Optional[datetime] = None,
    db: Session = Depends(get_db)
):
    """Obtener todos los pagos"""
    query = db.query(Payment)
    
    if cliente_id:
        query = query.filter(Payment.cliente_id == cliente_id)
    if propiedad_id:
        query = query.filter(Payment.propiedad_id == propiedad_id)
    if fecha_inicio:
        query = query.filter(Payment.fecha_pago >= fecha_inicio)
    if fecha_fin:
        query = query.filter(Payment.fecha_pago <= fecha_fin)
    
    return query.order_by(Payment.fecha_pago.desc()).all()

@router.post("/payments", response_model=PaymentSchema)
def create_payment(
    payment: PaymentCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Crear un nuevo pago"""
    db_payment = Payment(**payment.dict())
    db.add(db_payment)
    db.commit()
    db.refresh(db_payment)
    return db_payment

@router.put("/payments/{payment_id}", response_model=PaymentSchema)
def update_payment(
    payment_id: int,
    payment_update: PaymentUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Actualizar un pago"""
    db_payment = db.query(Payment).filter(Payment.id == payment_id).first()
    if not db_payment:
        raise HTTPException(status_code=404, detail="Pago no encontrado")
    
    update_data = payment_update.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_payment, field, value)
    
    db.commit()
    db.refresh(db_payment)
    return db_payment

@router.delete("/payments/{payment_id}")
def delete_payment(
    payment_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Eliminar un pago"""
    db_payment = db.query(Payment).filter(Payment.id == payment_id).first()
    if not db_payment:
        raise HTTPException(status_code=404, detail="Pago no encontrado")
    
    db.delete(db_payment)
    db.commit()
    return {"message": "Pago eliminado exitosamente"}

# ========== EXPENSES ==========

@router.get("/expenses", response_model=List[ExpenseSchema])
def get_expenses(
    categoria: Optional[str] = None,
    fecha_inicio: Optional[datetime] = None,
    fecha_fin: Optional[datetime] = None,
    db: Session = Depends(get_db)
):
    """Obtener todos los gastos"""
    query = db.query(Expense)
    
    if categoria:
        query = query.filter(Expense.categoria == categoria)
    if fecha_inicio:
        query = query.filter(Expense.fecha_gasto >= fecha_inicio)
    if fecha_fin:
        query = query.filter(Expense.fecha_gasto <= fecha_fin)
    
    return query.order_by(Expense.fecha_gasto.desc()).all()

@router.post("/expenses", response_model=ExpenseSchema)
def create_expense(
    expense: ExpenseCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Crear un nuevo gasto"""
    expense_data = expense.dict()
    expense_data['creado_por'] = current_user.id
    db_expense = Expense(**expense_data)
    db.add(db_expense)
    db.commit()
    db.refresh(db_expense)
    return db_expense

@router.put("/expenses/{expense_id}", response_model=ExpenseSchema)
def update_expense(
    expense_id: int,
    expense_update: ExpenseUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Actualizar un gasto"""
    db_expense = db.query(Expense).filter(Expense.id == expense_id).first()
    if not db_expense:
        raise HTTPException(status_code=404, detail="Gasto no encontrado")
    
    update_data = expense_update.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_expense, field, value)
    
    db.commit()
    db.refresh(db_expense)
    return db_expense

@router.delete("/expenses/{expense_id}")
def delete_expense(
    expense_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Eliminar un gasto"""
    db_expense = db.query(Expense).filter(Expense.id == expense_id).first()
    if not db_expense:
        raise HTTPException(status_code=404, detail="Gasto no encontrado")
    
    db.delete(db_expense)
    db.commit()
    return {"message": "Gasto eliminado exitosamente"}

# ========== REPORTS ==========

@router.get("/summary")
def get_financial_summary(
    fecha_inicio: Optional[datetime] = None,
    fecha_fin: Optional[datetime] = None,
    db: Session = Depends(get_db)
):
    """Obtener resumen financiero"""
    if not fecha_inicio:
        fecha_inicio = datetime.utcnow() - timedelta(days=30)
    if not fecha_fin:
        fecha_fin = datetime.utcnow()
    
    # Total de pagos
    total_payments = db.query(func.sum(Payment.monto)).filter(
        Payment.fecha_pago >= fecha_inicio,
        Payment.fecha_pago <= fecha_fin
    ).scalar() or 0
    
    # Total de gastos
    total_expenses = db.query(func.sum(Expense.monto)).filter(
        Expense.fecha_gasto >= fecha_inicio,
        Expense.fecha_gasto <= fecha_fin
    ).scalar() or 0
    
    # Comisiones (pagos tipo "comision")
    total_commissions = db.query(func.sum(Payment.monto)).filter(
        Payment.fecha_pago >= fecha_inicio,
        Payment.fecha_pago <= fecha_fin,
        Payment.tipo == "comision"
    ).scalar() or 0
    
    return {
        "total_ingresos": float(total_payments),
        "total_gastos": float(total_expenses),
        "total_comisiones": float(total_commissions),
        "ganancia_neta": float(total_payments - total_expenses),
        "periodo": {
            "inicio": fecha_inicio.isoformat(),
            "fin": fecha_fin.isoformat()
        }
    }

