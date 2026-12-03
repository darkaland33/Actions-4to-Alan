import pytest

from calculadora import sumar, restar, multiplicar, dividir

def test_sumar():
    assert sumar(2, 4) == 6

def test_restar():
    assert restar(4, 2) == 2

def test_multiplicar():
    assert multiplicar(2, 4) == 8

def test_dividir():
    assert dividir(4, 2) == 2