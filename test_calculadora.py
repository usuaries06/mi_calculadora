# test_calculadora.py

import pytest
import calculadora

def test_sumar():
    assert calculadora.sumar(3, 2) == 5

def test_restar():
    assert calculadora.restar(5, 3) == 2

def test_multiplicar():
    assert calculadora.multiplicar(4, 2) == 8

def test_dividir():
    assert calculadora.dividir(10, 2) == 5

def test_dividir_por_cero():
    with pytest.raises(ValueError):
        calculadora.dividir(5, 0)
