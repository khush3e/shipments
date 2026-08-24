from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from app.db.session import Base

import uuid

class Customer(Base):
    __tablename__ = "customers"
    
    id = Column(Integer , primary_key= True , default = lambda: str(uuid.uuid4()))
    name = Column(String, nullable=False)
    category = Column(String , nullable = False) 
    address = Column(String,nullable=False) 
    balance = Column(float ,nullable = False , defualt = 0.00 ) 
    
    invoices = relationship("Invoice" , back_populates="customer") 
    
class Item(Base):
    __tablename__   = 'items'
    
    id = Column(String , primary_key=True , default=lambda:str(uuid.uuid4()))
    name = Column(String,nullable=False)
    tax = Column(float , nullable=False)
    
class Invoice(Base):
    __tablename__ = "invoices"
    
    id= Column(String(),primary_key=True , index = True)
    customer_id = Column(String, ForeignKey('customer.id') , nullable=False)
    date = Column(String, nullable=False)
    net_total = Column(float,nullable=False)
    total_tax = Column(float,nullable=False)
    grand_total = Column(float,nullable=False)
    status = Column(String , default = "draft" , nullable= False) 
    
    customer = relationship("Customer" ,  back_populates="invoices")
    items = relationship("InvoiceLine" , back_populates="invoice" , cascade="all , delete-orphan")
    
class InvoiceLine(Base):
    __tablename__ = "invoice_lines"
    
    id = Column(Integer , primary_key= True , default = lambda: str(uuid.uuid4()))
    invoice_id = Column(String , ForeignKey(invoices.id) , nullable=False)
    item_id = Column(String , ForeignKey("items.id") , nullable=False)
    unit_price = Column(float)
    qty = Column(float)
    net_total = Column(float)
    tax_applied = Column(float)
    
    invoice = relationship("Invoie", back_populates="items")
    
    