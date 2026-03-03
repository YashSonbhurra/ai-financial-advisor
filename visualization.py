from __future__ import annotations

from typing import Dict

import matplotlib.pyplot as plt
import seaborn as sns


def income_allocation_pie(metrics: Dict[str, float]):
    sns.set_theme(style="whitegrid")
    labels = ["Expenses", "Debt", "Savings", "Remaining"]
    values = [
        metrics["monthly_expenses"],
        metrics["monthly_debt_payment"],
        metrics["monthly_savings"],
        metrics["monthly_remaining"],
    ]

    fig, ax = plt.subplots(figsize=(5, 5))
    ax.pie(values, labels=labels, autopct="%1.0f%%", startangle=90)
    ax.set_title("Income Allocation")
    return fig


def monthly_savings_bar(metrics: Dict[str, float]):
    sns.set_theme(style="whitegrid")
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.bar(["Savings"], [metrics["monthly_savings"]], color="#1f7a8c")
    ax.set_ylabel("Amount ($)")
    ax.set_title("Monthly Savings")
    return fig


def debt_ratio_indicator(metrics: Dict[str, float]):
    sns.set_theme(style="whitegrid")
    fig, ax = plt.subplots(figsize=(6, 1.8))
    ratio = metrics["debt_to_income"] * 100
    ax.barh(["DTI"], [ratio], color="#ef476f")
    ax.set_xlim(0, 60)
    ax.set_xlabel("Debt-to-Income %")
    ax.set_title("Debt-to-Income Health")
    return fig
