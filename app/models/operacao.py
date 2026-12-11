from pydantic import BaseModel, Field
from typing import Literal
from datetime import date

class Operacao(BaseModel):
    ticker: str
    tipo: Literal["compra", "venda"] # limita podendo ser apenas compra ou venda  
    quantidade: int = Field(gt=0) # gt=0 quer dizer que o valor tem que ser maior que 0
    preco_unitario: float = Field(gt=0)
    data: date

    
