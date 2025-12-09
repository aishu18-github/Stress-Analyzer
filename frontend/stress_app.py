
import streamlit as st
import requests
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
import time
import numpy as np
from datetime import datetime

# ---------------- PROFESSIONAL THEME CONFIGURATION ----------------
# Modern color palette (Dark Professional)
BACKGROUND_COLOR = "#0f172a" # Deep navy background
SURFACE_COLOR = "#1e293b" # Card surfaces
SURFACE_LIGHT = "#334155" # Lighter surfaces
PRIMARY_COLOR = "#3b82f6" # Blue - Primary accent
SECONDARY_COLOR = "#10b981" # Emerald - Success/Good
WARNING_COLOR = "#f59e0b" # Amber - Warning
DANGER_COLOR = "#ef4444" # Red - Danger
TEXT_PRIMARY = "#f1f5f9" # Light text
TEXT_SECONDARY = "#94a3b8" # Muted text
BORDER_COLOR = "#475569" # Border color

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Stress Analysis",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Initialize session state
if 'analysis_result' not in st.session_state:
    st.session_state['analysis_result'] = None
if 'df' not in st.session_state:
    st.session_state['df'] = None 
if 'analysis_run' not in st.session_state:
    st.session_state['analysis_run'] = False
if 'history' not in st.session_state:
    st.session_state['history'] = []

# ---------------- PROFESSIONAL CUSTOM STYLE ----------------
st.markdown(f"""
    <style>
        /* Base Styles - Remove ALL Streamlit spacing */
        .stApp {{
            background-color: {BACKGROUND_COLOR};
            color: {TEXT_PRIMARY};
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
        }}

        /* REMOVE ALL DEFAULT STREAMLIT CONTAINER SPACING */
        .main .block-container {{
            padding-top: 0.5rem !important;
            padding-bottom: 0.5rem !important;
            padding-left: 1rem !important;
            padding-right: 1rem !important;
        }}

        /* Remove Streamlit's default form container completely */
        .stForm {{
            border: none !important;
            background: transparent !important;
            padding: 0 !important;
            margin: 0 !important;
        }}

        /* Remove all form borders and backgrounds */
        div[data-testid="stForm"] {{
            border: none !important;
            background: transparent !important;
            padding: 0 !important;
            margin: 0 !important;
        }}

        /* Fix for Streamlit columns spacing */
        [data-testid="column"] {{
            padding: 0 0.5rem !important;
        }}

        /* Remove default Streamlit vertical spacing */
        div[data-testid="stVerticalBlock"] > div[style*="flex-direction: column;"] > div[data-testid="stVerticalBlock"] {{
            gap: 0 !important;
        }}

        /* Typography */
        h1, h2, h3, h4 {{
            color: {TEXT_PRIMARY} !important;
            font-weight: 600;
            margin-top: 0 !important;
            margin-bottom: 0.5rem !important;
            letter-spacing: -0.025em;
            padding: 0 !important;
        }}

        h1 {{
            font-size: 2.5rem;
            background: linear-gradient(135deg, {PRIMARY_COLOR}, {SECONDARY_COLOR});
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            margin-bottom: 0.25rem !important;
        }}

        /* Header with gradient accent */
        .header-accent {{
            height: 4px;
            background: linear-gradient(90deg, {PRIMARY_COLOR}, {SECONDARY_COLOR});
            margin-bottom: 1.5rem;
            border-radius: 2px;
        }}

        /* Custom Input Section - NOT using Streamlit form */
        .custom-input-section {{
            background: {SURFACE_COLOR};
            border: 1px solid {BORDER_COLOR};
            border-radius: 12px;
            padding: 1.5rem;
            margin-bottom: 2rem;
            box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1), 0 2px 4px -1px rgba(0, 0, 0, 0.06);
        }}

        /* Professional Input Fields */
        .stNumberInput > div > div {{
            background: transparent !important;
            border: none !important;
        }}

        .stNumberInput > label {{
            font-size: 0.875rem;
            font-weight: 500;
            color: {TEXT_SECONDARY};
            margin-bottom: 0.25rem;
        }}

        .stNumberInput input {{
            background: {BACKGROUND_COLOR} !important;
            border: 1px solid {BORDER_COLOR} !important;
            border-radius: 8px !important;
            padding: 0.75rem !important;
            color: {TEXT_PRIMARY} !important;
            font-size: 1rem !important;
            transition: all 0.2s ease !important;
        }}

        .stNumberInput input:focus {{
            border-color: {PRIMARY_COLOR} !important;
            box-shadow: 0 0 0 3px rgba(59, 130, 246, 0.1) !important;
        }}

        /* Professional Button */
        .stButton > button {{
            background: linear-gradient(135deg, {PRIMARY_COLOR}, {SECONDARY_COLOR});
            color: white;
            border: none;
            border-radius: 8px;
            padding: 0.875rem 1.5rem;
            font-weight: 600;
            font-size: 1rem;
            cursor: pointer;
            transition: all 0.3s ease;
            width: 100%;
            margin-top: 1.75rem;
        }}

        .stButton > button:hover {{
            transform: translateY(-2px);
            box-shadow: 0 10px 25px -5px rgba(59, 130, 246, 0.3);
        }}

        /* Metric Cards - Professional Design */
        .metric-card {{
            background: {SURFACE_COLOR};
            border: 1px solid {BORDER_COLOR};
            border-radius: 12px;
            padding: 1.25rem;
            height: 100%;
            transition: transform 0.3s ease;
            margin-bottom: 0 !important;
        }}

        .metric-card:hover {{
            transform: translateY(-4px);
            border-color: {PRIMARY_COLOR};
        }}

        .metric-value {{
            font-size: 2.5rem;
            font-weight: 700;
            margin: 0.5rem 0;
            line-height: 1;
        }}

        .metric-label {{
            font-size: 0.875rem;
            color: {TEXT_SECONDARY};
            font-weight: 500;
            text-transform: uppercase;
            letter-spacing: 0.05em;
        }}

        .metric-trend {{
            display: flex;
            align-items: center;
            gap: 0.25rem;
            font-size: 0.875rem;
            margin-top: 0.5rem;
        }}

        /* Chart Cards */
        .chart-container {{
            background: {SURFACE_COLOR};
            border: 1px solid {BORDER_COLOR};
            border-radius: 12px;
            padding: 1.25rem;
            height: 100%;
            margin-bottom: 1rem;
        }}

        /* Status Badges */
        .status-badge {{
            display: inline-flex;
            align-items: center;
            padding: 0.25rem 0.75rem;
            border-radius: 9999px;
            font-size: 0.75rem;
            font-weight: 600;
            text-transform: uppercase;
            letter-spacing: 0.05em;
        }}

        .status-low {{
            background: rgba(16, 185, 129, 0.1);
            color: {SECONDARY_COLOR};
            border: 1px solid rgba(16, 185, 129, 0.2);
        }}

        .status-moderate {{
            background: rgba(245, 158, 11, 0.1);
            color: {WARNING_COLOR};
            border: 1px solid rgba(245, 158, 11, 0.2);
        }}

        .status-high {{
            background: rgba(239, 68, 68, 0.1);
            color: {DANGER_COLOR};
            border: 1px solid rgba(239, 68, 68, 0.2);
        }}

        /* Progress Bar */
        .progress-container {{
            width: 100%;
            background: {SURFACE_LIGHT};
            border-radius: 9999px;
            overflow: hidden;
            margin: 0.75rem 0;
        }}

        .progress-bar {{
            height: 8px;
            border-radius: 9999px;
            transition: width 0.3s ease;
        }}

        /* Tab Styling */
        .stTabs [data-baseweb="tab-list"] {{
            gap: 2rem;
            background: transparent;
            border-bottom: 1px solid {BORDER_COLOR};
            padding-bottom: 0;
        }}

        .stTabs [data-baseweb="tab"] {{
            padding: 0.75rem 0;
            color: {TEXT_SECONDARY};
            font-weight: 500;
            border-bottom: 2px solid transparent;
            margin-bottom: 0;
        }}

        .stTabs [aria-selected="true"] {{
            color: {PRIMARY_COLOR} !important;
            border-bottom-color: {PRIMARY_COLOR} !important;
        }}

        /* Custom Scrollbar */
        ::-webkit-scrollbar {{
            width: 8px;
            height: 8px;
        }}

        ::-webkit-scrollbar-track {{
            background: {SURFACE_COLOR};
        }}

        ::-webkit-scrollbar-thumb {{
            background: {BORDER_COLOR};
            border-radius: 4px;
        }}

        ::-webkit-scrollbar-thumb:hover {{
            background: {PRIMARY_COLOR};
        }}

        /* Element spacing */
        .element-container {{
            margin-bottom: 0.5rem !important;
        }}

        /* Info text under inputs */
        .input-info {{
            font-size: 0.75rem;
            color: #94a3b8;
            margin-top: 0.25rem;
            display: block;
        }}

        /* Empty state styling */
        .empty-state {{
            text-align: center;
            padding: 2rem 1rem;
            background: {SURFACE_COLOR};
            border-radius: 12px;
            border: 2px dashed {BORDER_COLOR};
            margin: 1rem 0;
        }}

        /* Remove all Streamlit default margins */
        .css-1d391kg, .css-12oz5g7, .css-1v0mbdj {{
            margin: 0 !important;
            padding: 0 !important;
        }}

        /* Fix button container */
        .stButton {{
            margin-top: 0 !important;
            padding-top: 0 !important;
        }}
    </style>
""", unsafe_allow_html=True)

# ---------------- HELPER FUNCTIONS ----------------
def get_stress_color(stress_level):
    if stress_level <= 1.5:
        return SECONDARY_COLOR, "status-low", "Low Stress"
    elif stress_level <= 3.5:
        return WARNING_COLOR, "status-moderate", "Moderate Stress"
    else:
        return DANGER_COLOR, "status-high", "High Stress"

def create_gauge_chart(value, max_value=5):
    color, status_class, _ = get_stress_color(value)
    
    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=value,
        number={'suffix': "/5", 'font': {'size': 40, 'color': TEXT_PRIMARY}},
        domain={'x': [0, 1], 'y': [0, 1]},
        title={'text': "Stress Level", 'font': {'size': 16, 'color': TEXT_SECONDARY}},
        gauge={
            'axis': {
                'range': [0, max_value],
                'tickwidth': 1,
                'tickcolor': TEXT_PRIMARY,
                'tickfont': {'color': TEXT_SECONDARY, 'size': 12}
            },
            'bar': {'color': color, 'thickness': 0.4},
            'bgcolor': SURFACE_LIGHT,
            'borderwidth': 2,
            'bordercolor': BORDER_COLOR,
            'steps': [
                {'range': [0, 1.5], 'color': 'rgba(16, 185, 129, 0.2)'},
                {'range': [1.5, 3.5], 'color': 'rgba(245, 158, 11, 0.2)'},
                {'range': [3.5, 5], 'color': 'rgba(239, 68, 68, 0.2)'}
            ],
            'threshold': {
                'line': {'color': color, 'width': 4},
                'thickness': 0.75,
                'value': value
            }
        }
    ))
    
    fig.update_layout(
        height=300,
        paper_bgcolor=SURFACE_COLOR,
        font={'color': TEXT_PRIMARY},
        margin=dict(l=20, r=20, t=50, b=20)
    )
    
    return fig

def create_radar_chart(df):
    categories = ['Heart Rate', 'Sleep Hours', 'Snoring Rate', 'Body Temp']
    
    # Normalize values for radar chart
    normalized = [
        (df.loc[df['Parameter'] == 'Heart Rate', 'Value'].iloc[0] - 50) / 150,
        (df.loc[df['Parameter'] == 'Sleep Hours', 'Value'].iloc[0]) / 12,
        (df.loc[df['Parameter'] == 'Snoring Rate', 'Value'].iloc[0]) / 100,
        (df.loc[df['Parameter'] == 'Body Temp', 'Value'].iloc[0] - 90) / 20
    ]
    
    fig = go.Figure(data=go.Scatterpolar(
        r=normalized,
        theta=categories,
        fill='toself',
        fillcolor=f'rgba(59, 130, 246, 0.2)',
        line=dict(color=PRIMARY_COLOR, width=2),
        marker=dict(size=8, color=PRIMARY_COLOR),
        hovertemplate='%{theta}: %{r:.2%}<extra></extra>'
    ))
    
    fig.update_layout(
        polar=dict(
            radialaxis=dict(
                visible=True,
                range=[0, 1],
                tickfont=dict(color=TEXT_SECONDARY, size=10),
                gridcolor=BORDER_COLOR
            ),
            angularaxis=dict(
                gridcolor=BORDER_COLOR,
                linecolor=BORDER_COLOR,
                tickfont=dict(color=TEXT_PRIMARY, size=11)
            ),
            bgcolor=SURFACE_LIGHT
        ),
        showlegend=False,
        height=300,
        paper_bgcolor=SURFACE_COLOR,
        font={'color': TEXT_PRIMARY},
        margin=dict(l=40, r=40, t=30, b=30)
    )
    
    return fig

# ---------------- MAIN DASHBOARD LAYOUT ----------------
st.markdown("<div class='header-accent'></div>", unsafe_allow_html=True)

# Header with title and timestamp
col_title, col_timestamp = st.columns([3, 1])
with col_title:
    st.markdown("<h1>Stress Analyzer</h1>", unsafe_allow_html=True)
    st.markdown("<p style='color: #94a3b8; font-size: 1.1rem; margin-top: 0;'>Real-time biometric stress assessment and predictive analytics</p>", unsafe_allow_html=True)

with col_timestamp:
    current_time = datetime.now().strftime("%Y-%m-%d %H:%M")
    st.markdown(f"""
        <div style='text-align: right; padding-top: 0.5rem;'>
            <div style='font-size: 0.875rem; color: #94a3b8;'>Last Updated</div>
            <div style='font-size: 1rem; color: #f1f5f9; font-weight: 500;'>{current_time}</div>
        </div>
    """, unsafe_allow_html=True)

# ---------------- INPUT SECTION - Using DIV instead of st.form ----------------
st.markdown("<div class='custom-input-section'>", unsafe_allow_html=True)

# Section header with icon
col_icon, col_title = st.columns([1, 20])
with col_icon:
    st.markdown("### 🧬")
with col_title:
    st.markdown("### Biometric Parameters")

# 4-column input layout
col1, col2, col3, col4 = st.columns(4)

with col1:
    heart_rate = st.number_input(
        "Heart Rate",
        min_value=50,
        max_value=200,
        value=80,
        key='hr_input',
        help="Resting heart rate in beats per minute"
    )
    st.markdown(f"<span class='input-info'>50-100 bpm normal range</span>", unsafe_allow_html=True)

with col2:
    sleep_hours = st.number_input(
        "Sleep Duration",
        min_value=0.0,
        max_value=24.0,
        value=7.0,
        step=0.1,
        key='sleep_input',
        help="Hours of sleep in last 24 hours"
    )
    st.markdown(f"<span class='input-info'>7-9 hours recommended</span>", unsafe_allow_html=True)

with col3:
    snoring_rate = st.number_input(
        "Snoring Rate",
        min_value=0,
        max_value=100,
        value=25,
        key='snore_input',
        help="Snoring intensity in decibels"
    )
    st.markdown(f"<span class='input-info'>Below 50 dB optimal</span>", unsafe_allow_html=True)

with col4:
    body_temp = st.number_input(
        "Body Temperature",
        min_value=90.0,
        max_value=110.0,
        value=98.6,
        step=0.1,
        key='temp_input',
        help="Core body temperature in °F"
    )
    st.markdown(f"<span class='input-info'>97-99°F normal range</span>", unsafe_allow_html=True)

# Centered Analyze button
_, center_col, _ = st.columns([1, 2, 1])
with center_col:
    analyze_clicked = st.button(
        "🚀 Analyze Stress Levels",
        type="primary",
        width='stretch' 
    )

st.markdown("</div>", unsafe_allow_html=True)

# ---------------- ANALYSIS LOGIC ----------------
if analyze_clicked:
    st.session_state['analysis_run'] = True
    
    with st.spinner("Analyzing biometric patterns..."):
        time.sleep(0.8) # Simulate processing
        
        try:
            response = requests.post(
                "http://127.0.0.1:8000/predict",
                json={
                    "heart_rate": heart_rate,
                    "sleep_hours": sleep_hours,
                    "snoring_rate": snoring_rate,
                    "body_temp": body_temp,
                }
            )
            
            if response.status_code == 200:
                result = response.json()
                st.session_state['analysis_result'] = result
                
                # Create DataFrame for visualization
                st.session_state['df'] = pd.DataFrame({
                    "Parameter": ["Heart Rate", "Sleep Hours", "Snoring Rate", "Body Temp"],
                    "Value": [heart_rate, sleep_hours, snoring_rate, body_temp],
                    "Normalized": [
                        max(0, min(1, (heart_rate - 50) / 150)),
                        max(0, min(1, sleep_hours / 12)),
                        max(0, min(1, snoring_rate / 100)),
                        max(0, min(1, (body_temp - 90) / 20))
                    ]
                })
                
                # Add to history
                if len(st.session_state['history']) >= 10:
                    st.session_state['history'].pop(0)
                st.session_state['history'].append({
                    'timestamp': current_time,
                    'stress_level': result['stress_level'],
                    'category': result['category']
                })
                
            else:
                st.error(f"⚠️ Server Error: {response.status_code}")
                st.session_state['analysis_run'] = False
                
        except requests.exceptions.ConnectionError:
            st.error("🔌 Connection Error: Ensure the analytics server is running")
            st.session_state['analysis_run'] = False

# ---------------- RESULTS DISPLAY ----------------
if st.session_state['analysis_run'] and st.session_state['analysis_result']:
    result = st.session_state['analysis_result']
    df = st.session_state['df']
    
    stress_level = result['stress_level']
    category = result['category']
    message = result['message']
    
    # Get stress styling
    stress_color, status_class, status_text = get_stress_color(stress_level)
    
    # ========== PRIMARY METRICS ROW ==========
    st.markdown("### 📊 Assessment Overview")
    
    metric_col1, metric_col2, metric_col3, metric_col4 = st.columns(4)
    
    with metric_col1:
        st.markdown(f"""
            <div class='metric-card'>
                <div class='metric-label'>Stress Level</div>
                <div class='metric-value' style='color: {stress_color};'>{stress_level:.1f}</div>
                <span class='status-badge {status_class}'>{status_text}</span>
                <div class='progress-container'>
                    <div class='progress-bar' style='width: {(stress_level/5)*100}%; background: {stress_color};'></div>
                </div>
                <div class='metric-trend'>
                    <span style='color: #94a3b8;'>Scale: 0-5</span>
                </div>
            </div>
        """, unsafe_allow_html=True)
    
    with metric_col2:
        risk_level = "Low" if stress_level <= 2 else "Moderate" if stress_level <= 4 else "High"
        risk_color = SECONDARY_COLOR if risk_level == "Low" else WARNING_COLOR if risk_level == "Moderate" else DANGER_COLOR
        
        st.markdown(f"""
            <div class='metric-card'>
                <div class='metric-label'>Health Risk</div>
                <div class='metric-value' style='color: {risk_color};'>{risk_level}</div>
                <div style='font-size: 0.875rem; color: #94a3b8; margin-top: 0.5rem;'>
                    Based on biometric analysis
                </div>
                <div class='metric-trend'>
                    <span style='color: #94a3b8;'>Assessment: {category}</span>
                </div>
            </div>
        """, unsafe_allow_html=True)
    
    with metric_col3:
        avg_value = df['Normalized'].mean() * 100
        avg_color = SECONDARY_COLOR if avg_value >= 60 else WARNING_COLOR if avg_value >= 40 else DANGER_COLOR
        
        st.markdown(f"""
            <div class='metric-card'>
                <div class='metric-label'>Biometric Score</div>
                <div class='metric-value' style='color: {avg_color};'>{avg_value:.0f}%</div>
                <div class='progress-container'>
                    <div class='progress-bar' style='width: {avg_value}%; background: {avg_color};'></div>
                </div>
                <div class='metric-trend'>
                    <span style='color: #94a3b8;'>Overall health indicator</span>
                </div>
            </div>
        """, unsafe_allow_html=True)
    
    with metric_col4:
        st.markdown(f"""
            <div class='metric-card'>
                <div class='metric-label'>Recommendation</div>
                <div style='color: #f1f5f9; font-size: 0.95rem; margin: 1rem 0; line-height: 1.4;'>
                    {message}
                </div>
                <div class='metric-trend'>
                    <span style='color: #94a3b8;'>Personalized guidance</span>
                </div>
            </div>
        """, unsafe_allow_html=True)
    
    # ========== VISUALIZATION SECTION ==========
    st.markdown("### 📈 Detailed Analysis")
    
    # Tabs for different visualizations
    tab1, tab2, tab3 = st.tabs(["Biometric Profile", "Stress Gauge", "Parameter Details"])
    
    with tab1:
        col_left, col_right = st.columns([1, 1])
        
        with col_left:
            st.markdown("<div class='chart-container'>", unsafe_allow_html=True)
            st.markdown("#### 📊 Biometric Radar Profile")
            fig_radar = create_radar_chart(df)
            st.plotly_chart(fig_radar, width='stretch') # UPDATED: Replaced deprecated use_container_width=True
            st.markdown("</div>", unsafe_allow_html=True)
        
        with col_right:
            st.markdown("<div class='chart-container'>", unsafe_allow_html=True)
            st.markdown("#### 📈 Parameter Comparison")
            
            fig_bar = px.bar(
                df,
                x='Parameter',
                y='Normalized',
                color='Parameter',
                color_discrete_sequence=[PRIMARY_COLOR, SECONDARY_COLOR, WARNING_COLOR, DANGER_COLOR],
                text_auto='.0%'
            )
            
            fig_bar.update_layout(
                plot_bgcolor=SURFACE_COLOR,
                paper_bgcolor=SURFACE_COLOR,
                font={'color': TEXT_PRIMARY},
                showlegend=False,
                height=300,
                margin=dict(l=20, r=20, t=30, b=20)
            )
            
            fig_bar.update_xaxes(
                gridcolor=BORDER_COLOR,
                title=''
            )
            
            fig_bar.update_yaxes(
                gridcolor=BORDER_COLOR,
                title='Normalized Value',
                tickformat='.0%'
            )
            
            st.plotly_chart(fig_bar, width='stretch') # UPDATED: Replaced deprecated use_container_width=True
            st.markdown("</div>", unsafe_allow_html=True)
    
    with tab2:
        st.markdown("<div class='chart-container'>", unsafe_allow_html=True)
        col_gauge, col_info = st.columns([2, 1])
        
        with col_gauge:
            st.markdown("#### 🎯 Stress Level Gauge")
            fig_gauge = create_gauge_chart(stress_level)
            st.plotly_chart(fig_gauge, width='stretch') # UPDATED: Replaced deprecated use_container_width=True
        
        with col_info:
            st.markdown("#### ℹ️ Interpretation")
            
            # Section 1: Current Level
            st.markdown("**Current Level**")
            st.markdown(f"<h2 style='color: {stress_color};'>{stress_level:.1f}/5.0</h2>", unsafe_allow_html=True)
            
            # Section 2: Classification
            with st.container():
                st.markdown("**Classification**")
                st.markdown(f"<h3 style='color: {stress_color};'>{category}</h3>", unsafe_allow_html=True)
            
            st.divider()
            
            # Section 3: Recommended Actions
            st.markdown("**Recommended Actions**")
            st.markdown("""
            - **Monitor biometric trends**: Keep track of your stress levels over time
            - **Follow personalized recommendations**: Implement the suggested changes
            - **Schedule regular assessments**: Check your stress levels weekly
            - **Consult healthcare provider**: Seek professional advice if needed
            """)
    
    with tab3:
        st.markdown("<div class='chart-container'>", unsafe_allow_html=True)
        st.markdown("#### 🔍 Parameter Details")
        
        # Create a detailed table with styling
        detailed_df = df.copy()
        detailed_df['Status'] = ['Optimal' if x < 70 else 'Elevated' if x < 90 else 'High' for x in [heart_rate, sleep_hours, snoring_rate, body_temp]]
        detailed_df['Impact'] = ['High' if param in ['Heart Rate', 'Sleep Hours'] else 'Medium' for param in detailed_df['Parameter']]
        
        # Display as a styled dataframe
        st.dataframe(
            detailed_df,
            column_config={
                "Parameter": st.column_config.TextColumn("Parameter", width="medium"),
                "Value": st.column_config.NumberColumn("Value", format="%.1f"),
                "Normalized": st.column_config.ProgressColumn(
                    "Normalized",
                    format="%.0%",
                    min_value=0,
                    max_value=1,
                ),
                "Status": st.column_config.SelectboxColumn(
                    "Status",
                    options=["Optimal", "Elevated", "High"]
                ),
                "Impact": st.column_config.TextColumn("Impact")
            },
            hide_index=True,
            width='stretch' # UPDATED: Replaced deprecated use_container_width=True
        )
        st.markdown("</div>", unsafe_allow_html=True)
    
  # ========== HISTORY SECTION ==========
if st.session_state['history']:
    st.markdown("### 📅 Analysis History")
    
    history_df = pd.DataFrame(st.session_state['history'])
    
    # Always show at least basic statistics
    col_stats1, col_stats2, col_stats3, col_stats4 = st.columns(4)
    
    with col_stats1:
        avg_stress = history_df['stress_level'].mean()
        st.metric(
            label="Average Stress",
            value=f"{avg_stress:.1f}/5.0",
            delta=None
        )
    
    with col_stats2:
        total_analyses = len(history_df)
        st.metric(
            label="Total Analyses",
            value=total_analyses,
            delta=None
        )
    
    with col_stats3:
        if len(history_df) > 1:
            latest = history_df['stress_level'].iloc[-1]
            previous = history_df['stress_level'].iloc[-2]
            change = latest - previous
            trend = "↑" if change > 0 else "↓" if change < 0 else "→"
            st.metric(
                label="Recent Trend",
                value=f"{trend} {abs(change):.1f}",
                delta=f"{'Increase' if change > 0 else 'Decrease' if change < 0 else 'Stable'}"
            )
        else:
            st.metric(
                label="Recent Trend",
                value="→ 0.0",
                delta="First Analysis"
            )
    
    with col_stats4:
        unique_days = len(pd.to_datetime(history_df['timestamp']).dt.date.unique())
        st.metric(
            label="Days Tracked",
            value=unique_days,
            delta=None
        )
    
    # Show chart only if we have at least 2 data points
    if len(history_df) > 1:
        st.markdown("<div class='chart-container'>", unsafe_allow_html=True)
        st.markdown("#### 📈 Stress Level Trend")
        
        fig = px.line(
            history_df,
            x='timestamp',
            y='stress_level',
            markers=True,
            title="Your Stress Level Over Time"
        )
        
        fig.update_traces(
            line_color=PRIMARY_COLOR,
            line_width=2,
            marker=dict(size=8, color=PRIMARY_COLOR)
        )
        
        fig.update_layout(
            plot_bgcolor=SURFACE_COLOR,
            paper_bgcolor=SURFACE_COLOR,
            font={'color': TEXT_PRIMARY},
            height=300,
            margin=dict(l=20, r=20, t=50, b=20),
            xaxis_title='Date & Time',
            yaxis_title='Stress Level (0-5)',
            yaxis_range=[0, 5]
        )
        
        st.plotly_chart(fig, use_container_width=True)
        st.markdown("</div>", unsafe_allow_html=True)
    
    # Show analysis frequency
    st.markdown("<div class='chart-container'>", unsafe_allow_html=True)
    st.markdown("#### 📊 Analysis Frequency")
    
    if len(history_df) > 2:
        # Calculate time between analyses
        history_df['timestamp_dt'] = pd.to_datetime(history_df['timestamp'])
        history_df = history_df.sort_values('timestamp_dt')
        history_df['time_diff'] = history_df['timestamp_dt'].diff().dt.total_seconds() / 3600  # hours
        
        avg_frequency = history_df['time_diff'].mean()
        
        col_freq1, col_freq2, col_freq3 = st.columns(3)
        
        with col_freq1:
            st.metric(
                label="Avg. Time Between",
                value=f"{avg_frequency:.1f} hrs",
                delta=None
            )
        
        with col_freq2:
            analyses_per_week = len(history_df) / (history_df['timestamp_dt'].max() - history_df['timestamp_dt'].min()).days * 7
            st.metric(
                label="Analyses/Week",
                value=f"{analyses_per_week:.1f}",
                delta=None
            )
        
        with col_freq3:
            consistency = "Regular" if avg_frequency < 48 else "Occasional" if avg_frequency < 168 else "Sporadic"
            st.metric(
                label="Consistency",
                value=consistency,
                delta=None
            )
    else:
        st.info("⏳ Perform more analyses to see frequency statistics")
    
    st.markdown("</div>", unsafe_allow_html=True)

else:
    # ========== WELCOME / EMPTY STATE ==========
    empty_col1, empty_col2, empty_col3 = st.columns([1, 2, 1])
    
    with empty_col2:
        st.markdown(f"""
            <div class='empty-state'>
                <div style='font-size: 4rem; margin-bottom: 1rem;'>🧠</div>
                <h3 style='color: #f1f5f9; margin-bottom: 1rem;'>Ready for Analysis</h3>
                <p style='color: #94a3b8; line-height: 1.6; margin-bottom: 2rem;'>
                    Enter your biometric parameters above and click "Analyze Stress Levels" 
                    to generate a comprehensive stress assessment report with actionable insights.
                </p>
                <div style='display: inline-flex; align-items: center; gap: 0.5rem; color: {PRIMARY_COLOR}; font-weight: 500;'>
                    <span>← Input your data to begin</span>
                </div>
            </div>
        """, unsafe_allow_html=True)

# ========== FOOTER ==========
st.markdown("---")
st.markdown(f"""
    <div style='text-align: center; padding: 1rem; color: #64748b; font-size: 0.875rem;'>
        <div>Stress Analyzer • Powered by Predictive AI</div>
        <div style='margin-top: 0.5rem;'>For professional medical advice, please consult a healthcare provider</div>
    </div>
""", unsafe_allow_html=True)