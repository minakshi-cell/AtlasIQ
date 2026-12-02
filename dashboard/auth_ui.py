import base64
from pathlib import Path

import pandas as pd
import streamlit as st


def india_map_coordinates(latitude, longitude):
    x = (longitude - 68.0) / (98.0 - 68.0) * 666.66669
    y = (37.0 - latitude) / (37.0 - 6.0) * 777.33331
    return x, y

def render_auth_page():
    project_root = Path(__file__).resolve().parents[1]
    warehouse_path = project_root / "data" / "warehouses.csv"
    warehouses = pd.read_csv(warehouse_path)
    map_path = Path(__file__).resolve().parent / "assets" / "india_outline.svg"
    india_svg = map_path.read_text(encoding="utf-8")
    india_svg = india_svg.replace(
        'style="fill:#ffffff;fill-opacity:0;stroke:#000000;stroke-width:2;stroke-opacity:1;stroke-miterlimit:4;stroke-dasharray:none"',
        'style="fill:#0877a8;fill-opacity:0.65;stroke:#39dce8;stroke-width:3;stroke-opacity:1;stroke-linejoin:round"'
    )
    warehouse_points = {}
    for _, warehouse in warehouses.iterrows():
        x, y = india_map_coordinates(warehouse["latitude"], warehouse["longitude"])
        warehouse_points[warehouse["warehouse_id"]] = (x, y)

    hub_x, hub_y = warehouse_points["WH001"]
    network_svg = [
        '<defs><clipPath id="indiaClip"><use href="#path2779"/></clipPath></defs>',
        '<g clip-path="url(#indiaClip)" fill="none" stroke="#39dce8" stroke-width="2" opacity="0.65">'
    ]

    for warehouse_id, (x, y) in warehouse_points.items():
        if warehouse_id != "WH001":
            network_svg.append(
                f'<line x1="{hub_x:.2f}" y1="{hub_y:.2f}" '
                f'x2="{x:.2f}" y2="{y:.2f}"/>'
            )

    network_svg.append('</g>')

    for warehouse_id, (x, y) in warehouse_points.items():
        network_svg.append(
            f'<circle cx="{x:.2f}" cy="{y:.2f}" r="11" '
            'fill="#39dce8" opacity="0.18"/>'
        )
        network_svg.append(
            f'<circle cx="{x:.2f}" cy="{y:.2f}" r="5" '
            'fill="#f5c76b" stroke="#ffffff" stroke-width="1.5"/>'
        )

    india_svg = india_svg.replace(
        '</svg>',
        ''.join(network_svg) + '</svg>'
    )
    india_map_data = base64.b64encode(india_svg.encode("utf-8")).decode("ascii")

    st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@500;600;700&display=swap');

    .stApp {
        background:
            radial-gradient(ellipse at 15% 55%, #063b5b 0%, transparent 48%),
            linear-gradient(115deg, #031629, #06172b 55%, #020e1d);
        color: #edf4fa;
        font-family: 'DM Sans', sans-serif;
    }

    [data-testid="stHeader"] { background: transparent; }
    #MainMenu, footer { visibility: hidden; }

    .block-container {
        max-width: 1500px;
        padding: 1.5rem 3rem 2rem 3rem;
    }

    .topbar {
        display: flex;
        align-items: center;
        justify-content: space-between;
        padding: 8px 0 24px 0;
        border-bottom: 1px solid rgba(29, 194, 207, .18);
        margin-bottom: 28px;
    }

    .logo {
        font-family: 'Playfair Display', serif;
        font-size: 43px;
        color: #f4f7fa;
        letter-spacing: -1.5px;
    }

    .logo span { color: #e6ad32; }
    .tagline {
        color: #c4d1df;
        font-size: 15px;
        font-style: italic;
        border-left: 1px solid #547084;
        padding-left: 22px;
        margin-left: 22px;
    }

    .secure {
        color: #d4e3ed;
        font-size: 14px;
        text-align: right;
    }

    .hero {
        padding: 52px 22px 25px 5px;
        min-height: 620px;
    }

    .hero h1 {
        font-family: 'Playfair Display', serif;
        font-size: clamp(38px, 4vw, 58px);
        line-height: 1.12;
        font-weight: 600;
        color: #f4f5f8;
        margin: 0 0 22px 0;
    }

    .hero h1 span { color: #eab13b; }

    .hero-desc {
        color: #d7e1eb;
        font-size: 17px;
        line-height: 1.75;
        max-width: 570px;
        margin-bottom: 25px;
    }

    .map-panel > * {
        position: relative;
        z-index: 1;
    }

    .map-panel {
        position: relative;
        height: 360px;
        border: 1px solid rgba(20, 201, 222, .25);
        border-radius: 18px;
        margin: 22px 0;
        padding: 24px;
        overflow: visible;
        background:
            radial-gradient(ellipse at 55% 50%, rgba(0, 185, 220, .23), transparent 58%),
            linear-gradient(135deg, rgba(5, 43, 70, .7), rgba(3, 19, 38, .25));
    }


    .india-map {
        filter:
            drop-shadow(0 0 5px rgba(57, 220, 232, 0.85))
            drop-shadow(0 0 16px rgba(0, 185, 232, 0.55));
    }
    .map-title {
        color: #42dbe1;
        font-size: 12px;
        letter-spacing: 2px;
        font-weight: 700;
    }

    .map-network {
        color: #65d9f5;
        font-size: 32px;
        letter-spacing: 12px;
        text-align: center;
        margin-top: 26px;
        text-shadow: 0 0 22px #00b9e8;
    }

    .map-caption {
        color: #b6c9d9;
        text-align: center;
        font-size: 12px;
        margin-top: 10px;
    }

    .feature {
        color: #e4edf4;
        font-size: 15px;
        padding: 9px 0;
        border-bottom: 1px solid rgba(100, 160, 185, .13);
    }

    .feature b { color: #20d0d0; margin-right: 12px; }

    .auth-card {
        background: linear-gradient(145deg, rgba(5, 24, 43, .98), rgba(2, 16, 32, .98));
        border: 1px solid rgba(0, 194, 218, .65);
        border-radius: 23px;
        padding: 30px 34px 24px 34px;
        box-shadow: 0 0 35px rgba(0, 193, 218, .13);
        margin-top: 5px;
    }

    .auth-logo {
        font-family: 'Playfair Display', serif;
        font-size: 42px;
        text-align: center;
        color: #f5f7fa;
        margin-bottom: 2px;
    }

    .auth-logo span { color: #eab13b; }

    .auth-heading {
        text-align: center;
        font-size: 27px;
        font-weight: 700;
        color: #f3f6fa;
        margin-top: 5px;
    }

    .auth-subtitle {
        text-align: center;
        color: #b9c8d7;
        font-size: 14px;
        margin: 5px 0 23px 0;
    }

    .security-note {
        text-align: center;
        color: #b9c8d7;
        font-size: 12px;
        margin-top: 18px;
    }

    [data-testid="stTextInput"] label {
        color: #dbe6ef !important;
        font-size: 13px !important;
    }

    [data-testid="stTextInput"] input {
        background: #0a1b2d !important;
        color: #f3f7fb !important;
        border: 1px solid #34495c !important;
        border-radius: 9px !important;
        min-height: 47px;
    }

    [data-testid="stTextInput"] input:focus {
        border-color: #09c6ce !important;
        box-shadow: 0 0 0 1px #09c6ce !important;
    }

    .stButton > button, .stFormSubmitButton > button {
        width: 100%;
        min-height: 47px;
        border-radius: 9px;
        font-weight: 700;
        border: 1px solid #08c5c6;
        background: linear-gradient(100deg, #08bdbb, #05aeb8);
        color: #ffffff;
    }

    .stButton > button:hover, .stFormSubmitButton > button:hover {
        border-color: #eab13b;
        color: white;
        background: linear-gradient(100deg, #079f9f, #078caa);
    }

    @media (max-width: 850px) {
        .block-container { padding: 1rem; }
        .hero { min-height: auto; padding: 20px 5px; }
        .tagline { display: none; }
        .logo { font-size: 34px; }
        .auth-card { padding: 22px 18px; }
    }
    </style>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="topbar">
        <div style="display:flex;align-items:center;">
            <div class="logo">Atlas<span>IQ</span></div>
            <div class="tagline">Flood & Supply Chain<br>Risk Intelligence</div>
        </div>
        <div class="secure">♢ &nbsp; Secure &amp; Trusted</div>
    </div>
    """, unsafe_allow_html=True)

    left, right = st.columns([1.18, 1], gap="large")

    with left:
        st.markdown(f"""
        <div class="hero">
            <h1>Smarter Insights.<br><span>Safer Tomorrow.</span></h1>
            <div class="hero-desc">
                AtlasIQ empowers you with flood risk analytics and supply
                chain intelligence to build a more resilient and prepared tomorrow.
            </div>
            <div class="map-panel">
                <div class="map-title">INDIA • RISK INTELLIGENCE NETWORK</div>
                <img src="data:image/svg+xml;base64,{india_map_data}" alt="India risk intelligence map" class="india-map" style="width:auto;max-width:100%;height:260px;object-fit:contain;display:block;margin:12px auto 0;"/>
                <div class="map-caption">Connected warehouses • Flood monitoring • Risk signals</div>
            </div>
            <div class="feature"><b>◉</b> Real-Time Flood Risk Monitoring</div>
            <div class="feature"><b>↗</b> Supply Chain Risk Analysis</div>
            <div class="feature"><b>◇</b> Data-Driven Decisions</div>
            <div class="feature"><b>⚡</b> Greater Resilience</div>
        </div>
        """, unsafe_allow_html=True)

    with right:
        st.markdown('<div class="auth-card">', unsafe_allow_html=True)
        st.markdown("""
        <div class="auth-logo">Atlas<span>IQ</span></div>
        <div class="auth-heading">Welcome Back</div>
        <div class="auth-subtitle">Sign in to your account to continue</div>
        """, unsafe_allow_html=True)

        if "auth_view" not in st.session_state:
            st.session_state.auth_view = "login"

        view = st.session_state.auth_view
        result = None

        if view == "login":
            with st.form("atlas_login_form"):
                identifier = st.text_input("Email Address or Username")
                password = st.text_input("Password", type="password")
                submitted = st.form_submit_button("Sign In")
                if submitted:
                    result = {
                        "action": "login",
                        "identifier": identifier,
                        "password": password
                    }

            col1, col2 = st.columns(2)
            with col1:
                if st.button("Create New Account"):
                    st.session_state.auth_view = "signup"
                    st.rerun()
            with col2:
                if st.button("Forgot Password?"):
                    st.session_state.auth_view = "forgot"
                    st.rerun()

        elif view == "signup":
            st.markdown('<div class="auth-heading">Create Account</div>', unsafe_allow_html=True)
            with st.form("atlas_signup_form"):
                username = st.text_input("Username")
                email = st.text_input("Email Address")
                password = st.text_input("Password (12–128 characters)", type="password")
                confirm = st.text_input("Confirm Password", type="password")
                submitted = st.form_submit_button("Create Account")
                if submitted:
                    result = {
                        "action": "signup",
                        "username": username,
                        "email": email,
                        "password": password,
                        "confirm": confirm
                    }
            if st.button("Back to Sign In"):
                st.session_state.auth_view = "login"
                st.rerun()

        else:
            st.markdown('<div class="auth-heading">Reset Password</div>', unsafe_allow_html=True)
            with st.form("atlas_forgot_form"):
                email = st.text_input("Registered Email Address")
                submitted = st.form_submit_button("Send Reset Link")
                if submitted:
                    result = {"action": "forgot", "email": email}
            if st.button("Back to Sign In"):
                st.session_state.auth_view = "login"
                st.rerun()

        st.markdown("""
        <div class="security-note">◇ &nbsp; Your data is protected with AtlasIQ security</div>
        """, unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

    return result
