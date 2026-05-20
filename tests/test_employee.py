import pytest

from src.employee import Employee, Role, SalaryCalculator


@pytest.mark.parametrize(
    "salary,expected",
    [
        (2999.99, 2999.99 * 0.90),
        (3000.00, 3000.00 * 0.80),
        (3500.00, 3500.00 * 0.80),
    ],
)
def test_salary_developer_rules(salary, expected):
    calc = SalaryCalculator()
    employee = Employee(
        name="Dev",
        email="dev@empresa.com",
        base_salary=salary,
        role=Role.DESENVOLVEDOR,
    )

    assert calc.calculate(employee) == pytest.approx(expected)


@pytest.mark.parametrize(
    "salary,expected",
    [
        (1999.99, 1999.99 * 0.85),
        (2000.00, 2000.00 * 0.75),
        (2500.00, 2500.00 * 0.75),
    ],
)
def test_salary_dba_rules(salary, expected):
    calc = SalaryCalculator()
    employee = Employee(
        name="Dba",
        email="dba@empresa.com",
        base_salary=salary,
        role=Role.DBA,
    )

    assert calc.calculate(employee) == pytest.approx(expected)


@pytest.mark.parametrize(
    "salary,expected",
    [
        (1999.99, 1999.99 * 0.85),
        (2000.00, 2000.00 * 0.75),
        (2500.00, 2500.00 * 0.75),
    ],
)
def test_salary_tester_rules(salary, expected):
    calc = SalaryCalculator()
    employee = Employee(
        name="Tester",
        email="tester@empresa.com",
        base_salary=salary,
        role=Role.TESTADOR,
    )

    assert calc.calculate(employee) == pytest.approx(expected)


@pytest.mark.parametrize(
    "salary,expected",
    [
        (4999.99, 4999.99 * 0.80),
        (5000.00, 5000.00 * 0.70),
        (6000.00, 6000.00 * 0.70),
    ],
)
def test_salary_manager_rules(salary, expected):
    calc = SalaryCalculator()
    employee = Employee(
        name="Manager",
        email="manager@empresa.com",
        base_salary=salary,
        role=Role.GERENTE,
    )

    assert calc.calculate(employee) == pytest.approx(expected)