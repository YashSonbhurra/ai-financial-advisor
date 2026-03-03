from __future__ import annotations

from typing import Dict, Optional

import google.generativeai as genai
from google.api_core import exceptions as google_exceptions

from finance_analysis import FinancialInputs


def init_model(api_key: Optional[str]) -> Optional[genai.GenerativeModel]:
    if not api_key:
        return None
    genai.configure(api_key=api_key)
    return genai.GenerativeModel("gemini-2.5-flash-lite")


def _safe_prompt_header() -> str:
    return (
        "You are a financial guidance assistant. Provide clear, practical, and cautious advice. "
        "Avoid guaranteeing outcomes. Use short sections with headings." 
    )


def generate_financial_advice(
    model: Optional[genai.GenerativeModel],
    inputs: FinancialInputs,
    metrics: Dict[str, float],
) -> str:
    if not model:
        return (
            "## Summary\n"
            "Add your Google AI API key to generate personalized advice.\n\n"
            "## Quick Tips\n"
            "- Track expenses weekly\n"
            "- Prioritize high-interest debt\n"
            "- Build 3 months of emergency savings\n"
        )

    prompt = (
        f"{_safe_prompt_header()}\n\n"
        "User financial data:\n"
        f"Income: ${metrics['monthly_income']:.2f}\n"
        f"Expenses: ${metrics['monthly_expenses']:.2f}\n"
        f"Savings: ${metrics['monthly_savings']:.2f}\n"
        f"Debt Payment: ${metrics['monthly_debt_payment']:.2f}\n"
        f"Savings Ratio: {metrics['savings_ratio'] * 100:.1f}%\n"
        f"Debt-to-Income Ratio: {metrics['debt_to_income'] * 100:.1f}%\n"
        f"Risk Preference: {inputs.risk_preference}\n"
        f"Primary Goal: {inputs.primary_goal}\n\n"
        "Return a response with sections: Summary, Budget, Debt Strategy, Investments, Next Steps."
    )

    try:
        response = model.generate_content(prompt)
        return response.text or "No response generated."
    except google_exceptions.ResourceExhausted:
        return (
            "## Rate Limit Reached\n"
            "Your Gemini quota is exhausted or rate-limited right now. "
            "Please wait a minute and try again.\n"
        )


def generate_goal_plan(
    model: Optional[genai.GenerativeModel],
    goal_name: str,
    inputs: FinancialInputs,
    metrics: Dict[str, float],
) -> str:
    if not model:
        return (
            f"## {goal_name}\n"
            "Add your Google AI API key to generate a goal-based plan.\n"
        )

    prompt = (
        f"{_safe_prompt_header()}\n\n"
        f"Goal: {goal_name}\n"
        f"Income: ${metrics['monthly_income']:.2f}\n"
        f"Expenses: ${metrics['monthly_expenses']:.2f}\n"
        f"Savings: ${metrics['monthly_savings']:.2f}\n"
        f"Debt Payment: ${metrics['monthly_debt_payment']:.2f}\n"
        f"Risk Preference: {inputs.risk_preference}\n"
        "Provide a 3-step plan with timelines and monthly targets."
    )

    try:
        response = model.generate_content(prompt)
        return response.text or "No response generated."
    except google_exceptions.ResourceExhausted:
        return (
            "## Rate Limit Reached\n"
            "Your Gemini quota is exhausted or rate-limited right now. "
            "Please wait a minute and try again.\n"
        )


def finance_chatbot_response(
    model: Optional[genai.GenerativeModel],
    message: str,
    context: str,
) -> str:
    if not model:
        return "Add your Google AI API key to enable the chatbot."

    prompt = (
        f"{_safe_prompt_header()}\n\n"
        f"Context:\n{context}\n\n"
        f"User question: {message}\n"
        "Respond in 4-6 sentences with helpful steps."
    )

    try:
        response = model.generate_content(prompt)
        return response.text or "No response generated."
    except google_exceptions.ResourceExhausted:
        return (
            "The Google AI API is rate-limited right now. Please wait a minute and try again."
        )
