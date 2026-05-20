from dataclasses import dataclass
from enum import Enum


class Role(Enum):
    DESENVOLVEDOR = "DESENVOLVEDOR"
    DBA = "DBA"
    TESTADOR = "TESTADOR"
    GERENTE = "GERENTE"


@dataclass
class Employee:
    name: str
    email: str
    base_salary: float
    role: Role


class SalaryCalculator:
    def calculate(self, employee: Employee) -> float:
        if employee.role == Role.DESENVOLVEDOR:
            return self._apply(employee.base_salary, 3000.0, 0.20, 0.10)
        if employee.role in (Role.DBA, Role.TESTADOR):
            return self._apply(employee.base_salary, 2000.0, 0.25, 0.15)
        if employee.role == Role.GERENTE:
            return self._apply(employee.base_salary, 5000.0, 0.30, 0.20)
        return employee.base_salary # pragma: no cover

    def _apply(self, salary: float, limit: float, high_rate: float, low_rate: float) -> float:
        if salary >= limit:
            return salary * (1.0 - high_rate)
        return salary * (1.0 - low_rate)
