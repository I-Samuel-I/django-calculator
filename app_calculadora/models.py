from django.db import models

class OperationHistory(models.Model):
    session_id = models.CharField(max_length=100) # Id para cada usuário sem precisar de login
    num1 = models.FloatField()
    num2 = models.FloatField()
    operation = models.CharField(max_length=20)
    result = models.FloatField(max_length=50)
    created_at = models.DateTimeField(auto_now_add=True) # Não to usando, mas armazena data e hora

    def __str__(self):
        return f"{self.num1} {self.operation} {self.num2} = {self.result}"
