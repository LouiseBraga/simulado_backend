class Calculator:
    def add(self, a: float, b: float) -> float:
        """Metodo ja implementado para servir de exemplo."""
        return a + b

    def subtract(self, a: float, b: float) -> float:
        """Realiza a subtração de dois números."""
        return a - b

    def multiply(self, a: float, b: float) -> float:
        """Realiza a multiplicação de dois números."""
        return a * b

    def divide(self, a: float, b: float) -> float:
        """Realiza a divisão de dois números e trata a divisão por zero."""
        if b == 0:
            raise ValueError("Erro: Não é possível dividir por zero.")
        return a / b