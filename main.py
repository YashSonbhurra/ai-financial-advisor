from __future__ import annotations

import pathlib

import streamlit as st

from ai_advisor import (
    finance_chatbot_response,
    generate_financial_advice,
    generate_goal_plan,
    init_model,
)
from config import get_google_ai_api_key
from finance_analysis import FinancialInputs, build_financial_summary, compute_metrics
from utils import split_advice_sections, split_goal_sections
from visualization import debt_ratio_indicator, income_allocation_pie, monthly_savings_bar


def load_css() -> None:
    css_path = pathlib.Path(__file__).with_name("styles.css")
    if css_path.exists():
        st.markdown(f"<style>{css_path.read_text()}</style>", unsafe_allow_html=True)


def sidebar_inputs() -> FinancialInputs:
    st.sidebar.header("Your Inputs")
    monthly_income = st.sidebar.number_input("Monthly Income ($)", min_value=0.0, value=6000.0)
    monthly_expenses = st.sidebar.number_input("Monthly Expenses ($)", min_value=0.0, value=3200.0)
    monthly_savings = st.sidebar.number_input("Monthly Savings ($)", min_value=0.0, value=800.0)
    monthly_debt_payment = st.sidebar.number_input("Monthly Debt Payment ($)", min_value=0.0, value=400.0)
    risk_preference = st.sidebar.selectbox(
        "Risk Preference", ["Conservative", "Balanced", "Growth"]
    )
    primary_goal = st.sidebar.text_input("Primary Financial Goal", "Build emergency fund")

    return FinancialInputs(
        monthly_income=monthly_income,
        monthly_expenses=monthly_expenses,
        monthly_savings=monthly_savings,
        monthly_debt_payment=monthly_debt_payment,
        risk_preference=risk_preference,
        primary_goal=primary_goal,
    )


def render_metrics(metrics):
    st.subheader("Financial Snapshot")
    col1, col2, col3 = st.columns(3)
    col1.metric("Savings Ratio", f"{metrics['savings_ratio']*100:.1f}%")
    col2.metric("Debt-to-Income", f"{metrics['debt_to_income']*100:.1f}%")
    col3.metric("Monthly Remaining", f"${metrics['monthly_remaining']:.0f}")

    st.progress(min(metrics["savings_ratio"], 1.0))


def render_advice(advice_text: str) -> None:
    st.subheader("AI Recommendations")
    sections = split_advice_sections(advice_text)
    cols = st.columns(2)
    for idx, (title, body) in enumerate(sections):
        with cols[idx % 2]:
            st.markdown("<div class='card'>", unsafe_allow_html=True)
            st.markdown(f"### {title}")
            st.write(body)
            st.markdown("</div>", unsafe_allow_html=True)


def render_goal_plan(plan_text: str) -> None:
    st.subheader("Goal-Based Plan")
    for title, body in split_goal_sections(plan_text):
        st.markdown("<div class='card'>", unsafe_allow_html=True)
        st.markdown(f"### {title}")
        st.write(body)
        st.markdown("</div>", unsafe_allow_html=True)


def render_chatbot(model, context_summary: str) -> None:
    head_col, input_col = st.columns([1, 2])
    with head_col:
        st.subheader("AI Chatbot")
    
    if "chat_history" not in st.session_state:
        st.session_state.chat_history = [
            ("assistant", "Hello! I've analyzed your financial snapshot. How can I help you reach your goals today?")
        ]

    def on_chat_submit():
        user_message = st.session_state.chat_input_widget
        if user_message:
            st.session_state.chat_history.append(("user", user_message))
            
            with st.spinner("Thinking..."):
                response = finance_chatbot_response(model, user_message, context_summary)
            st.session_state.chat_history.append(("assistant", response))
            
            st.session_state.chat_input_widget = ""

    with input_col:
        st.text_input(
            "Message", 
            label_visibility="collapsed", 
            placeholder="Ask a finance question...",
            key="chat_input_widget",
            on_change=on_chat_submit
        )

    for role, content in reversed(st.session_state.chat_history):
        with st.chat_message(role):
            st.write(content)


def render_features() -> None:
    st.subheader("Key Features")
    col1, col2 = st.columns(2)
    
    features = [
        ("🤖 AI-Powered Insights", "Receive personalized financial recommendations based on your unique income, expenses, and risk profile using Gemini 2.5 Flash Lite."),
        ("📊 Visual Analytics", "Understand your money at a glance with interactive charts for income allocation, savings tracking, and debt-to-income health indicators."),
        ("🎯 Goal-Based Planning", "Turn your primary financial objectives into actionable 3-step plans with specific timelines and monthly targets."),
        ("💬 Interactive AI Chatbot", "Have a follow-up conversation with our AI to dive deeper into your results or ask general finance questions.")
    ]

    for idx, (title, desc) in enumerate(features):
        with [col1, col2][idx % 2]:
            st.markdown(f"""
                <div class='card'>
                    <h4>{title}</h4>
                    <p style='font-size: 0.95rem; opacity: 0.9;'>{desc}</p>
                </div>
            """, unsafe_allow_html=True)


def main() -> None:
    st.set_page_config(
        page_title="AI Financial Advisor",
        page_icon="💹",
        layout="wide",
        initial_sidebar_state="expanded",
    )
    load_css()

    st.title("AI Financial Advisor")
    st.markdown("<span class='badge'>Gemini-powered insights</span>", unsafe_allow_html=True)

    inputs = sidebar_inputs()
    api_key = get_google_ai_api_key()
    model = init_model(api_key)

    if "analysis_results" not in st.session_state:
        st.session_state.analysis_results = None

    analyze = st.sidebar.button("Analyze & Advise")
    if analyze:
        with st.spinner("Analyzing your finances..."):
            metrics = compute_metrics(inputs)
            summary = build_financial_summary(inputs, metrics)
            advice = generate_financial_advice(model, inputs, metrics)
            goal_plan = generate_goal_plan(model, inputs.primary_goal, inputs, metrics)

            st.session_state.analysis_results = {
                "metrics": metrics,
                "summary": summary,
                "advice": advice,
                "goal_plan": goal_plan,
            }

        if not api_key:
            st.warning("Add your Google AI API key in .env to enable AI features.")
        else:
            st.success("Analysis complete.")

    if st.session_state.analysis_results:
        res = st.session_state.analysis_results
        render_metrics(res["metrics"])

        col1, col2 = st.columns(2)
        with col1:
            st.pyplot(income_allocation_pie(res["metrics"]), clear_figure=True)
            st.pyplot(debt_ratio_indicator(res["metrics"]), clear_figure=True)
        with col2:
            st.pyplot(monthly_savings_bar(res["metrics"]), clear_figure=True)

        render_advice(res["advice"])
        render_goal_plan(res["goal_plan"])
        
        st.divider()
        render_chatbot(model, res["summary"])
    else:
        render_features()
        st.info("Enter your details in the sidebar and click Analyze & Advise to get started.")

    st.divider()
    st.subheader("About This Tool")
    st.write(
        "This dashboard turns raw financial inputs into structured insights, AI guidance, "
        "and goal-based planning using Gemini."
    )


if __name__ == "__main__":
    main()
