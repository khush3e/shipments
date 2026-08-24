from pydantic import BaseModel, field_validator
from typing import List , Optional, Any
from datetime import date


class StandardResponse(BaseModel):
    status : int
    data: Optional[Any] = None
    messaage: Optional[str] = None
    
class CreateCustomerRequest(BaseModel):
    name: str
    categor: str
    address: str
    opening_balance : float
    
    @field_validator("category")
    @classmethod
    def validate_category(cls , v: str) -> str:
        if v.lower() not in ("b2b", "b2c"):
            raise ValueError("category has to be b2b or b2c")
        return v.lower()

    @field_validator("opening_balance")
    @classmethod
    def validate_balance(cls , v: float) ->float:
        if v<0:
            raise ValueError("balance can not be less than 0") 
        return v 


class createItemRequest(BaseModel):
    name: str
    tax : float
    
    @field_validator("tax")
    @classmethod
    def vaildate_tax(cla , v:float) -> float:
        if v< 0 :
            raise ValueError("tax can not be less than 0")
        return v
    
class InvoiceLineItemRequest(BaseModel):
    item_id : str
    unit_price : float
    qty: float
    
    @field_validator("qty")
    @classmethod
    def vaildate_qty(cla , v:float) -> float:
        if v< 1 :
            raise ValueError("qty can not be less than 1")
        return v
        
class CreateInvoiceRequest(BaseModel):
    id : str
    customer_id : str
    date: str
    items: List[InvoiceLineItemRequest]
    
    @field_validator("date")
    @classmethod
    def vaildate_qty(cla , v:str) -> str:
        try:
            datetime.strptime(v, "%Y-%m-%d")
        except ValueError:
            raise ValueError("date must be in DD-MM-YYYY format")
        return 
    