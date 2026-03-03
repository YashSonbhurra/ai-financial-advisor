from __future__ import annotations

from dataclasses import dataclass
from typing import Dict


@dataclass
class FinancialInputs:
    monthly_income: float
    monthly_expenses: float
    monthly_savings: float
    monthly_debt_payment: float
    risk_preference: str
    primary_goal: str


def compute_metrics(inputs: FinancialInputs) -> Dict[str, float]:
    income = max(inputs.monthly_income, 0.0)
    expenses = max(inputs.monthly_expenses, 0.0)
    savings = max(inputs.monthly_savings, 0.0)
    debt = max(inputs.monthly_debt_payment, 0.0)

    remaining = max(income - expenses - debt, 0.0)
    savings_ratio = (savings / income) if income else 0.0
    debt_to_income = (debt / income) if income else 0.0
    expense_ratio = (expenses / income) if income else 0.0
    emergency_fund_target = expenses * 3

    return {
        "monthly_income": income,
        "monthly_expenses": expenses,
        "monthly_savings": savings,
        "monthly_debt_payment": debt,
        "monthly_remaining": remaining,
        "savings_ratio": savings_ratio,
        "debt_to_income": debt_to_income,
        "expense_ratio": expense_ratio,
        "emergency_fund_target": emergency_fund_target,
    }


def build_financial_summary(inputs: FinancialInputs, metrics: Dict[str, float]) -> str:
    return (
        "Financial Summary:\n"
        f"Income: ${metrics['monthly_income']:.2f}\n"
        f"Expenses: ${metrics['monthly_expenses']:.2f}\n"
        f"Savings: ${metrics['monthly_savings']:.2f}\n"
        f"Debt Payment: ${metrics['monthly_debt_payment']:.2f}\n"
        f"Savings Ratio: {metrics['savings_ratio'] * 100:.1f}%\n"
        f"Debt-to-Income Ratio: {metrics['debt_to_income'] * 100:.1f}%\n"
        f"Emergency Fund Target (3 months): ${metrics['emergency_fund_target']:.2f}\n"
        f"Risk Preference: {inputs.risk_preference}\n"
        f"Primary Goal: {inputs.primary_goal}\n"
    )
