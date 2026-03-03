from __future__ import annotations

from typing import Dict

import matplotlib.pyplot as plt
import seaborn as sns


def income_allocation_pie(metrics: Dict[str, float]):
    plt.style.use("dark_background")
    sns.set_palette(["#9d50bb", "#00d2ff", "#ef476f", "#6e48aa"])
    
    labels = ["Expenses", "Debt", "Savings", "Remaining"]
    values = [
        metrics["monthly_expenses"],
        metrics["monthly_debt_payment"],
        metrics["monthly_savings"],
        metrics["monthly_remaining"],
    ]

    fig, ax = plt.subplots(figsize=(5, 5), facecolor="#1e1a33")
    ax.set_facecolor("#1e1a33")
    
    wedges, texts, autotexts = ax.pie(
        values, 
        labels=labels, 
        autopct="%1.0f%%", 
        startangle=90,
        textprops={'color':"w", 'weight': 'bold'}
    )
    ax.set_title("Income Allocation", color="w", pad=20, weight='bold')
    return fig


def monthly_savings_bar(metrics: Dict[str, float]):
    plt.style.use("dark_background")
    fig, ax = plt.subplots(figsize=(6, 4), facecolor="#1e1a33")
    ax.set_facecolor("#1e1a33")
    
    ax.bar(["Savings"], [metrics["monthly_savings"]], color="#00d2ff")
    ax.set_ylabel("Amount ($)", color="w")
    ax.set_title("Monthly Savings", color="w", weight='bold')
    ax.tick_params(colors='w')
    return fig


def debt_ratio_indicator(metrics: Dict[str, float]):
    plt.style.use("dark_background")
    fig, ax = plt.subplots(figsize=(6, 1.8), facecolor="#1e1a33")
    ax.set_facecolor("#1e1a33")
    
    ratio = metrics["debt_to_income"] * 100
    ax.barh(["DTI"], [ratio], color="#ef476f")
    ax.set_xlim(0, 60)
    ax.set_xlabel("Debt-to-Income %", color="w")
    ax.set_title("Debt-to-Income Health", color="w", weight='bold')
    ax.tick_params(colors='w')
    return fig
