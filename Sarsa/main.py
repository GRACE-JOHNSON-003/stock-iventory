import streamlit as st
from agent import SARSAAgent
from env import InventoryEnv
from utils import explain_decision_gpt
import random

st.title("🌐 Web SARSA Inventory Bot")

# Initialize environment & agent
if "env" not in st.session_state:
    st.session_state.env = InventoryEnv()
if "agent" not in st.session_state:
    st.session_state.agent = SARSAAgent(max_inventory=150, actions=[0,10,20,30,40,50])
if "state" not in st.session_state:
    st.session_state.state = 0
if "reward" not in st.session_state:
    st.session_state.reward = 0

env = st.session_state.env
agent = st.session_state.agent

# Product selection
product_ids = [p["id"] for p in env.products]
product_name_map = {p["id"]: p["title"] for p in env.products}
selected_product = st.selectbox("Select Product", product_ids, format_func=lambda x: product_name_map[x])
product_info = env.select_product(selected_product)
st.write(f"📦 Current stock for {product_info['title']}: {env.state}")

# Demand input
demand = st.slider("Today's Demand", 0, 50, 10)

# Run SARSA action
if st.button("Decide & Act"):
    state = env.state
    action = agent.choose_action(state)
    next_state, reward = env.step(action, demand)
    next_action = agent.choose_action(next_state)
    agent.update(state, action, reward, next_state, next_action)

    st.session_state.state = next_state
    st.session_state.reward = reward

    st.write(f"Action taken: {action}")
    st.write(f"Next Inventory: {next_state}")
    st.write(f"Reward: {reward:.2f}")

    explanation = explain_decision_gpt(state, action, next_state, reward)
    st.subheader("🤖 GPT-4 Explanation")
    st.write(explanation)

# Reset
if st.button("🔁 Reset Environment"):
    env.select_product(selected_product)
    st.session_state.state = env.state
    st.session_state.reward = 0
    st.info("Environment reset to initial stock.")

st.metric("Current Inventory", st.session_state.state)
st.metric("Last Reward", f"{st.session_state.reward:.2f}")
