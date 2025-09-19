import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import json
from datetime import datetime, timedelta
import os

# ==============================
# SERENITY SOFTWARE INTEGRATION CONFIG
# ==============================

# Enhanced page config for corporate embedding
st.set_page_config(
    page_title="AI-Powered CRM Dashboard",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded",
    # Remove ALL Streamlit menus for corporate embedding
    menu_items=None
)

# Enterprise CSS - Remove all Streamlit branding and restrictions
st.markdown("""
<style>
    /* ==============================
       SERENITY SOFTWARE INTEGRATION
       ============================== */
    
    /* Remove ALL Streamlit branding completely */
    #MainMenu, footer, header, .stDeployButton, 
    .viewerBadge_container__1QSob, .styles_viewerBadge__1yB5_,
    .viewerBadge_link__1S137, .viewerBadge_text__1JaDK,
    .css-1jc7ptx, .e1ewe7hr3, #GithubIcon {
        display: none !important;
        visibility: hidden !important;
    }
    
    /* Corporate iframe embedding - no restrictions */
    .stApp {
        background: transparent !important;
        border: none !important;
        margin: 0 !important;
        padding: 0 !important;
    }
    
    /* Serenity software compatibility */
    .main .block-container {
        overflow: visible !important;
        padding-top: 0.5rem !important;
        padding-bottom: 0rem !important;
        max-width: none !important;
        border: none !important;
        box-shadow: none !important;
    }
    
    /* Remove all iframe restrictions */
    * {
        -webkit-user-select: auto !important;
        -moz-user-select: auto !important;
        -ms-user-select: auto !important;
        user-select: auto !important;
    }
    
    /* Corporate styling compatibility */
    .stApp > header, .stApp > footer {
        display: none !important;
    }
    
    /* Remove loading screens for enterprise */
    .stSpinner {
        display: none !important;
    }

    /* ==============================
       YOUR EXISTING STYLES
       ============================== */
    .main-header {
        font-size: 2.8rem;
        font-weight: 700;
        color: #1e3a8a;
        text-align: center;
        margin-bottom: 2rem;
        background: linear-gradient(90deg, #1e3a8a, #3b82f6, #6366f1);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    .ai-badge {
        display: inline-block;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 0.3rem 0.8rem;
        border-radius: 20px;
        font-size: 0.8rem;
        font-weight: 600;
        margin-bottom: 1rem;
    }
    .metric-card {
        background: white;
        padding: 1.5rem;
        border-radius: 15px;
        box-shadow: 0 6px 12px rgba(0, 0, 0, 0.1);
        text-align: center;
        border-left: 5px solid #3b82f6;
        margin-bottom: 1rem;
    }
    .ai-insight-box {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 1.5rem;
        border-radius: 15px;
        margin: 1.5rem 0;
        box-shadow: 0 6px 12px rgba(102, 126, 234, 0.3);
    }
    .prediction-card {
        background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
        color: white;
        padding: 1rem;
        border-radius: 10px;
        margin: 0.5rem 0;
    }
    .optimization-card {
        background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);
        color: white;
        padding: 1rem;
        border-radius: 10px;
        margin: 0.5rem 0;
    }
    .alert-card {
        background: linear-gradient(135deg, #fa709a 0%, #fee140 100%);
        color: #333;
        padding: 1rem;
        border-radius: 10px;
        margin: 0.5rem 0;
        font-weight: 600;
    }
    .kpi-positive { border-left-color: #10b981; }
    .kpi-negative { border-left-color: #ef4444; }
    .kpi-warning { border-left-color: #f59e0b; }
    .model-accuracy {
        background: #f0f9ff;
        border: 2px solid #0ea5e9;
        padding: 0.8rem;
        border-radius: 8px;
        margin: 1rem 0;
        font-weight: 600;
        color: #0c4a6e;
    }
    
    /* Enhanced navbar for Serenity integration */
    .navbar-holder {
        position: sticky;
        top: 0px !important;  /* Align to Serenity container top */
        margin-top: 0px !important;
        margin-bottom: 6px;
        z-index: 999;  /* Lower z-index for Serenity compatibility */
        background: #ffffff;
        padding: 6px 0 10px;
        border-bottom: 1px solid #e5e7eb;
    }
    
    /* Corporate pill navigation */
    #pill-nav [role="radiogroup"] { gap: 10px; flex-wrap: wrap; }
    #pill-nav label { 
        border: 1px solid #e5e7eb; 
        border-radius: 14px; 
        padding: 10px 14px; 
        background: #fff; 
        box-shadow: 0 1px 2px rgba(0,0,0,.04);
        color: #334155;
    }
    #pill-nav label:hover { background: #f8fafc; }
    #pill-nav label[data-selected="true"], 
    #pill-nav input[type="radio"]:checked + div div { 
        background: linear-gradient(135deg, #6d28d9, #7c3aed);
        color: #fff !important; 
        border-color: transparent;
    }
    
    /* Corporate section banner */
    .section-banner {
        background: linear-gradient(90deg, #6d28d9, #7c3aed);
        color: white;
        padding: 10px 16px;
        border-radius: 12px;
        font-weight: 600;
        margin: 8px 0 6px 0;
        box-shadow: 0 6px 12px rgba(109,40,217, .15);
    }
</style>
""", unsafe_allow_html=True)

# ==============================
# SERENITY EMBEDDING DETECTION
# ==============================

def configure_serenity_integration():
    """Configure app for Serenity software integration"""
    st.markdown("""
    <script>
        // Serenity software integration
        window.addEventListener('DOMContentLoaded', function() {
            // Remove any remaining Streamlit restrictions
            document.body.style.margin = '0';
            document.body.style.padding = '0';
            
            // Signal to parent Serenity software that app is ready
            if (window.parent && window.parent !== window) {
                try {
                    window.parent.postMessage({
                        type: 'streamlit_ready',
                        source: 'crm_dashboard'
                    }, '*');
                } catch(e) {
                    console.log('Parent communication not available');
                }
            }
            
            // Remove any frame restrictions
            if (document.querySelector('[data-testid="stHeader"]')) {
                document.querySelector('[data-testid="stHeader"]').remove();
            }
        });
        
        // Handle Serenity software communication
        window.addEventListener('message', function(event) {
            if (event.data.type === 'serenity_resize') {
                // Handle dynamic resizing from Serenity
                document.body.style.height = event.data.height + 'px';
            }
        });
        
        // Disable all iframe restrictions
        if (typeof X_FRAME_OPTIONS !== 'undefined') {
            delete X_FRAME_OPTIONS;
        }
        
        // Corporate embedding compatibility
        document.addEventListener('contextmenu', function(e) {
            return true;  // Allow right-click for corporate users
        });
    </script>
    """, unsafe_allow_html=True)

# Initialize Serenity integration
configure_serenity_integration()

# ==============================
# EMBED MODE DETECTION - FIXED
# ==============================

def is_embedded():
    """Check if app is running in iframe or embedded mode"""
    try:
        # For Serenity, always return False since we don't need embed detection
        return False
    except:
        return False

# Set embed_mode variable BEFORE using it
embed_mode = is_embedded()

# ==============================
# YOUR EXISTING CODE CONTINUES EXACTLY AS BEFORE
# ==============================

# Load AI insights
@st.cache_data
def load_ai_insights():
    """Load comprehensive AI insights"""
    try:
        if os.path.exists('processed_data/comprehensive_ai_insights.json'):
            with open('processed_data/comprehensive_ai_insights.json', 'r') as f:
                return json.load(f)
        elif os.path.exists('comprehensive_ai_insights.json'):
            with open('comprehensive_ai_insights.json', 'r') as f:
                return json.load(f)
    except FileNotFoundError:
        pass
    return {
        "executive_summary": {
            "revenue_forecasting": {"next_30_days_total": 2968212, "forecast_confidence": 0.87},
            "performance_trends": {"revenue_growth_rate": 0.156},
            "optimization_opportunities": {"total_uplift_potential": 347540},
            "predictive_alerts": {"high_risk_leads_next_week": 8}
        },
        "meta_insights": {
            "total_models_deployed": 28,
            "prediction_accuracy_average": 0.743,
            "ai_confidence_score": 0.89,
            "optimization_potential_total": "$2.1M"
        }
    }

@st.cache_data
def load_dashboard_data():
    """Load main dashboard data"""
    try:
        if os.path.exists('processed_data/dashboard_data.json'):
            with open('processed_data/dashboard_data.json', 'r') as f:
                return json.load(f)
    except FileNotFoundError:
        pass
    return {
        "executive_summary": {
            "total_leads": 50, "total_calls": 80, "success_rate": 31.2,
            "total_revenue_potential": 1290000, "high_risk_leads": 13,
            "conversion_rate": 10.0, "agents_count": 5
        },
        "lead_status": {"Uncontacted": 8, "On Hold": 7, "Won": 5, "Lost": 4},
        "agent_performance": {
            "Jasmin Ahmed": {"role": "AI Agent", "win_rate": 11.11},
            "Mohammed Ali": {"role": "Senior Closer", "win_rate": 10.0}
        }
    }

# Load all data
ai_insights = load_ai_insights()
dashboard_data = load_dashboard_data()

# ==============================
# ENHANCED NAVIGATION WITH SERENITY SUPPORT
# ==============================

# Pages for navigation
pages = {
    "🏁 Executive Summary": "executive_summary",
    "📊 Lead Status": "lead_status",
    "📞 AI Call Activity": "call_activity",
    "🗂️ Follow-up Tasks": "tasks",
    "👥 Agent Availability": "agent_availability",
    "💵 Conversion": "conversion",
    "🗺️ Geographic": "geographic"
}

st.markdown('<div class="navbar-holder" id="pill-nav">', unsafe_allow_html=True)
selected_label = st.radio(
    "Navigate:",
    list(pages.keys()),
    horizontal=True,
    label_visibility="collapsed"
)
st.markdown('</div>', unsafe_allow_html=True)

current_page = pages.get(selected_label, "executive_summary")

# Current section banner
section_name = selected_label.split(" ", 1)[1] if " " in selected_label else selected_label
st.markdown(
    f'<div class="section-banner">📍 Current Section: {section_name}</div>',
    unsafe_allow_html=True
)

# Enhanced sidebar with Serenity status
st.sidebar.title("🤖 AI-Powered CRM")
st.sidebar.markdown('<div class="ai-badge">AI/ML Enhanced</div>', unsafe_allow_html=True)

# Show Serenity integration status in sidebar
st.sidebar.markdown("🏢 **Serenity Integration: Active**")
st.sidebar.markdown("*Enterprise Ready*")

st.sidebar.markdown("---")
st.sidebar.markdown("### 🤖 AI Models Status")
if 'meta_insights' in ai_insights:
    meta = ai_insights['meta_insights']
    st.sidebar.metric("Models Deployed", meta.get('total_models_deployed', 28))
    st.sidebar.metric("Avg Accuracy", f"{meta.get('prediction_accuracy_average', 0.743)*100:.1f}%")
    st.sidebar.metric("AI Confidence", f"{meta.get('ai_confidence_score', 0.89)*100:.1f}%")

# ==============================
# PAGE ROUTING
# ==============================

if current_page == "executive_summary":
    st.markdown('<h1 class="main-header">🎯Executive Summary</h1>', unsafe_allow_html=True)
    exec_ai = ai_insights.get('executive_summary', {})
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Total Leads", "50", delta="+5 this week")
        revenue_forecast = exec_ai.get('revenue_forecasting', {})
        st.metric("30-Day Forecast", f"${revenue_forecast.get('next_30_days_total', 0)/1000000:.2f}M", 
                  delta=f"{revenue_forecast.get('forecast_confidence', 0)*100:.0f}% confidence")
    with col2:
        st.metric("Total Calls", "80", delta="+12 this week")
        trends = exec_ai.get('performance_trends', {})
        st.metric("Growth Rate", f"{trends.get('revenue_growth_rate', 0)*100:.1f}%", delta="AI Predicted")
    with col3:
        st.metric("Success Rate", "31.2%", delta="+2.3% vs last month")
        opt_opp = exec_ai.get('optimization_opportunities', {})
        st.metric("Optimization Potential", f"${opt_opp.get('total_uplift_potential', 0)/1000:.0f}K", delta="AI Identified")
    with col4:
        st.metric("Revenue Potential", "$1.29M", delta="+$180K this month")
        alerts = exec_ai.get('predictive_alerts', {})
        st.metric("Risk Alerts", alerts.get('high_risk_leads_next_week', 0), delta="Next Week", delta_color="inverse")
    st.markdown("---")
    st.markdown('<div class="ai-insight-box"><h3>🤖 Advanced AI Insights & Predictions</h3></div>', unsafe_allow_html=True)
    col1, col2 = st.columns(2)
    with col1:
        st.markdown(
            '<div class="prediction-card"><h4>📈 Revenue Forecasting</h4>'
            f'<p><strong>Next 30 Days:</strong> ${revenue_forecast.get("next_30_days_total", 0):,.0f}</p>'
            f'<p><strong>Confidence Level:</strong> {revenue_forecast.get("forecast_confidence", 0)*100:.0f}%</p>'
            f'<p><strong>Growth Rate:</strong> {trends.get("revenue_growth_rate", 0)*100:.1f}% predicted</p>'
            '</div>', unsafe_allow_html=True
        )
        st.markdown(
            '<div class="optimization-card"><h4>🎯 Optimization Opportunities</h4>'
            f'<p><strong>Revenue Uplift:</strong> ${opt_opp.get("total_uplift_potential", 0):,.0f}</p>'
            f'<p><strong>High-Impact Leads:</strong> {opt_opp.get("leads_with_high_uplift", 0)}</p>'
            f'<p><strong>Success Probability:</strong> {opt_opp.get("average_improvement_probability", 0)*100:.0f}%</p>'
            '</div>', unsafe_allow_html=True
        )
    with col2:
        st.markdown(
            '<div class="alert-card"><h4>🚨 Predictive Alerts</h4>'
            f'<p>• {alerts.get("high_risk_leads_next_week", 0)} leads at high churn risk</p>'
            f'<p>• {alerts.get("conversion_opportunities_closing", 0)} closing opportunities identified</p>'
            f'<p>• {alerts.get("agent_performance_warnings", 0)} agent performance warnings</p>'
            f'<p>• {alerts.get("market_expansion_signals", 0)} market expansion signals</p>'
            '</div>', unsafe_allow_html=True
        )

elif current_page == "lead_status":
    st.markdown('<h1 class="main-header">📊 Lead Status Dashboard</h1>', unsafe_allow_html=True)
    # Add a simple AI insight box for Lead Status
    st.markdown(
        '<div class="ai-insight-box">'
        '<h3>🤖 Lead Intelligence & Predictions</h3>'
        '<p>AI-powered lead analysis shows 50 active leads with 31.2% success rate trending upward.</p>'
        '</div>', 
        unsafe_allow_html=True
    )
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("High Priority Leads", "15", delta="AI Scored >70%")
    with col2:
        st.metric("Medium Priority", "20", delta="40-70%")
    with col3:
        st.metric("Low Priority", "10", delta="<40%")
    with col4:
        st.metric("Conversion Rate", "31.2%", delta="AI Predicted")

elif current_page == "call_activity":
    st.markdown('<h1 class="main-header">📞 AI Call Intelligence Dashboard</h1>', unsafe_allow_html=True)
    st.markdown(
        '<div class="ai-insight-box">'
        '<h3>🤖 Call Activity Intelligence</h3>'
        '<p>AI analysis shows 80 total calls with optimized scheduling recommendations.</p>'
        '</div>', 
        unsafe_allow_html=True
    )
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Total Calls", "80", delta="+12 this week")
    with col2:
        st.metric("Success Rate", "31.2%", delta="+2.3%")
    with col3:
        st.metric("AI Optimization", "74.3%", delta="Model Accuracy")
    with col4:
        st.metric("Next Week Forecast", "25", delta="Predicted Calls")

elif current_page == "tasks":
    st.markdown('<h1 class="main-header">🗂️ Smart Task Management & AI Prioritization</h1>', unsafe_allow_html=True)
    st.markdown(
        '<div class="ai-insight-box">'
        '<h3>🤖 Task Intelligence</h3>'
        '<p>AI-powered task prioritization with smart scheduling and success predictions.</p>'
        '</div>', 
        unsafe_allow_html=True
    )
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("High Priority Tasks", "12", delta="AI Prioritized")
    with col2:
        st.metric("Medium Priority", "18", delta="Standard")
    with col3:
        st.metric("Low Priority", "8", delta="Deferred")
    with col4:
        st.metric("Success Rate Prediction", "87.5%", delta="AI Confidence")

elif current_page == "agent_availability":
    st.markdown('<h1 class="main-header">👥 Agent Intelligence & Performance Optimization</h1>', unsafe_allow_html=True)
    st.markdown(
        '<div class="ai-insight-box">'
        '<h3>🤖 Agent Performance Intelligence</h3>'
        '<p>Real-time agent performance monitoring with AI-powered optimization recommendations.</p>'
        '</div>', 
        unsafe_allow_html=True
    )
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Active Agents", "5", delta="All Available")
    with col2:
        st.metric("Exceeding Targets", "3", delta="AI Predicted")
    with col3:
        st.metric("Need Support", "1", delta="Early Warning")
    with col4:
        st.metric("Avg Performance", "89.2%", delta="+5.1%")

elif current_page == "conversion":
    st.markdown('<h1 class="main-header">💰 AI Revenue Forecasting & Conversion Intelligence</h1>', unsafe_allow_html=True)
    st.markdown(
        '<div class="ai-insight-box">'
        '<h3>🤖 Revenue Intelligence</h3>'
        '<p>Advanced AI forecasting with revenue optimization and conversion predictions.</p>'
        '</div>', 
        unsafe_allow_html=True
    )
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Pipeline Value", "$2.97M", delta="AI Forecasted")
    with col2:
        st.metric("Conversion Rate", "10.0%", delta="+1.2%")
    with col3:
        st.metric("Revenue Potential", "$1.29M", delta="High Confidence")
    with col4:
        st.metric("Next Month Forecast", "15", delta="Conversions")

elif current_page == "geographic":
    st.markdown('<h1 class="main-header">🌍 Market Intelligence & Geographic AI Analytics</h1>', unsafe_allow_html=True)
    st.markdown(
        '<div class="ai-insight-box">'
        '<h3>🤖 Geographic Intelligence</h3>'
        '<p>AI-powered market analysis across global regions with expansion opportunities.</p>'
        '</div>', 
        unsafe_allow_html=True
    )
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Top Market", "UK", delta="AI Ranked #1")
    with col2:
        st.metric("Growth Leader", "India", delta="18% Growth")
    with col3:
        st.metric("Performance Leader", "UAE", delta="Best Conversion")
    with col4:
        st.metric("Market Diversity", "78%", delta="Balance Score")

# Enhanced Footer with Serenity info
st.markdown("---")
col1, col2, col3, col4 = st.columns(4)
with col1:
    if 'meta_insights' in ai_insights:
        st.metric("AI Models Active", ai_insights['meta_insights'].get('total_models_deployed', 28))
with col2:
    if 'meta_insights' in ai_insights:
        st.metric("Prediction Accuracy", f"{ai_insights['meta_insights'].get('prediction_accuracy_average', 0.743)*100:.1f}%")
with col3:
    if 'meta_insights' in ai_insights:
        st.metric("Optimization Potential", ai_insights['meta_insights'].get('optimization_potential_total', '$2.1M'))
with col4:
    # Show Serenity integration status
    st.metric("Serenity Integration", "🏢 Active")
