"""
PATH Grants Dashboard - Streamlit App
Automated grant discovery for PATH.org
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta
from path_profile import PATH_PROFILE
from data_loader import get_grants, get_last_updated

# Page config
st.set_page_config(
    page_title="PATH Grants Dashboard",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .grant-card {
        padding: 1.5rem;
        border-radius: 0.5rem;
        border: 1px solid #e0e0e0;
        margin-bottom: 1rem;
        background: white;
    }
    .match-score-high {
        background: #10b981;
        color: white;
        padding: 0.25rem 0.75rem;
        border-radius: 9999px;
        font-weight: bold;
    }
    .match-score-medium {
        background: #f59e0b;
        color: white;
        padding: 0.25rem 0.75rem;
        border-radius: 9999px;
        font-weight: bold;
    }
    .match-score-low {
        background: #6b7280;
        color: white;
        padding: 0.25rem 0.75rem;
        border-radius: 9999px;
        font-weight: bold;
    }
    .deadline-urgent {
        color: #ef4444;
        font-weight: bold;
    }
    .deadline-soon {
        color: #f59e0b;
        font-weight: bold;
    }
</style>
""", unsafe_allow_html=True)

# Helper functions
def format_currency(amount):
    """Format currency in millions"""
    if amount >= 1_000_000:
        return f"${amount/1_000_000:.1f}M"
    else:
        return f"${amount/1_000:.0f}K"

def get_days_until_deadline(deadline_str):
    """Calculate days until deadline"""
    deadline = datetime.strptime(deadline_str, "%Y-%m-%d")
    today = datetime.now()
    delta = deadline - today
    return delta.days

def get_match_score_class(score):
    """Get CSS class for match score"""
    if score >= 90:
        return "match-score-high"
    elif score >= 75:
        return "match-score-medium"
    else:
        return "match-score-low"

def get_deadline_class(days):
    """Get CSS class for deadline urgency"""
    if days <= 14:
        return "deadline-urgent"
    elif days <= 30:
        return "deadline-soon"
    else:
        return ""

# Load grants from Vercel Blob or local
grants_data = get_grants()
df = pd.DataFrame(grants_data)

# Calculate days until deadline if not already present
if 'days_until_deadline' not in df.columns:
    df['days_until_deadline'] = df['deadline'].apply(get_days_until_deadline)

# Get last update time
last_updated = get_last_updated()

# Sidebar filters
st.sidebar.title("🎯 PATH Grants Dashboard")
st.sidebar.markdown("---")

st.sidebar.header("Filters")

# Match score filter
min_score = st.sidebar.slider(
    "Minimum Match Score",
    min_value=0,
    max_value=100,
    value=70,
    step=5,
    help="Only show grants with match score above this threshold"
)

# Focus area filter
focus_areas = st.sidebar.multiselect(
    "Focus Areas",
    options=df['focus_area'].unique().tolist(),
    default=df['focus_area'].unique().tolist(),
    help="Filter by PATH's focus areas"
)

# Funder filter
funders = st.sidebar.multiselect(
    "Funders",
    options=df['funder'].unique().tolist(),
    default=df['funder'].unique().tolist(),
    help="Filter by grant funder"
)

# Deadline filter
deadline_option = st.sidebar.radio(
    "Deadline Filter",
    options=["All", "Next 30 days", "Next 60 days", "Next 90 days"],
    help="Filter by upcoming deadlines"
)

# Budget range filter
budget_range = st.sidebar.slider(
    "Grant Amount Range (Millions)",
    min_value=0.0,
    max_value=20.0,
    value=(0.0, 20.0),
    step=0.5,
    help="Filter by grant amount range"
)

st.sidebar.markdown("---")
st.sidebar.info(f"""
**About PATH:**  
Global health nonprofit focused on vaccines, maternal health, and digital health innovation.  

**Budget Capacity:** ${PATH_PROFILE.grant_capacity_min/1_000_000:.0f}M - ${PATH_PROFILE.grant_capacity_max/1_000_000:.0f}M  
**Sweet Spot:** ${PATH_PROFILE.grant_sweet_spot_min/1_000_000:.0f}M - ${PATH_PROFILE.grant_sweet_spot_max/1_000_000:.0f}M
""")

# Apply filters
filtered_df = df[
    (df['match_score'] >= min_score) &
    (df['focus_area'].isin(focus_areas)) &
    (df['funder'].isin(funders)) &
    (df['amount_max'] / 1_000_000 >= budget_range[0]) &
    (df['amount_min'] / 1_000_000 <= budget_range[1])
]

# Apply deadline filter
if deadline_option != "All":
    days_map = {
        "Next 30 days": 30,
        "Next 60 days": 60,
        "Next 90 days": 90
    }
    days_threshold = days_map[deadline_option]
    filtered_df = filtered_df[filtered_df['days_until_deadline'] <= days_threshold]

# Sort by match score
filtered_df = filtered_df.sort_values('match_score', ascending=False)

# Main content
st.title("🏥 PATH Grants Discovery Dashboard")
st.markdown("*Automated grant opportunities for global health impact*")
st.caption(f"📅 Last updated: {last_updated}")
st.markdown("---")

# KPI row
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        label="Active Opportunities",
        value=len(filtered_df),
        delta=f"{len(filtered_df) - len(df[df['match_score'] < min_score])} filtered"
    )

with col2:
    urgent_grants = len(filtered_df[filtered_df['days_until_deadline'] <= 14])
    st.metric(
        label="Urgent (< 14 days)",
        value=urgent_grants,
        delta="🚨" if urgent_grants > 0 else None
    )

with col3:
    high_match = len(filtered_df[filtered_df['match_score'] >= 90])
    st.metric(
        label="High Match (90+)",
        value=high_match
    )

with col4:
    total_funding = filtered_df['amount_max'].sum()
    st.metric(
        label="Total Funding Available",
        value=format_currency(total_funding)
    )

st.markdown("---")

# Tabs
tab1, tab2, tab3 = st.tabs(["📋 Grant Opportunities", "📊 Analytics", "ℹ️ About"])

with tab1:
    if len(filtered_df) == 0:
        st.warning("No grants match your current filters. Try adjusting the criteria.")
    else:
        for idx, grant in filtered_df.iterrows():
            days_until = grant['days_until_deadline']
            deadline_class = get_deadline_class(days_until)
            match_class = get_match_score_class(grant['match_score'])
            
            with st.container():
                col_left, col_right = st.columns([3, 1])
                
                with col_left:
                    st.subheader(f"{grant['title']}")
                    st.caption(f"**{grant['funder']}** · {grant['id']}")
                    
                with col_right:
                    st.markdown(f"<span class='{match_class}'>{grant['match_score']}% Match</span>", unsafe_allow_html=True)
                    if deadline_class:
                        st.markdown(f"<p class='{deadline_class}'>⏰ {days_until} days left</p>", unsafe_allow_html=True)
                    else:
                        st.markdown(f"⏰ {days_until} days left")
                
                # Grant details in expander
                with st.expander("View Details"):
                    col1, col2 = st.columns([2, 1])
                    
                    with col1:
                        st.markdown(f"**Description:**  \n{grant['description']}")
                        st.markdown(f"**Eligibility:**  \n{grant['eligibility']}")
                        
                    with col2:
                        st.markdown(f"**Amount Range:**  \n{format_currency(grant['amount_min'])} - {format_currency(grant['amount_max'])}")
                        st.markdown(f"**Deadline:** {grant['deadline']}")
                        st.markdown(f"**Posted:** {grant['posted_date']}")
                        st.markdown(f"**Focus Area:** {grant['focus_area'].replace('_', ' ').title()}")
                    
                    st.markdown("**Why PATH Matches:**")
                    for reason in grant['match_reasons']:
                        st.markdown(f"- {reason}")
                    
                    st.button(f"Apply Now 🔗", key=f"apply_{grant['id']}")
                
                st.markdown("---")

with tab2:
    st.header("📊 Grant Analytics")
    
    # Match score distribution
    col1, col2 = st.columns(2)
    
    with col1:
        fig_scores = px.histogram(
            filtered_df,
            x='match_score',
            nbins=20,
            title="Match Score Distribution",
            labels={'match_score': 'Match Score', 'count': 'Number of Grants'},
            color_discrete_sequence=['#10b981']
        )
        st.plotly_chart(fig_scores, use_container_width=True)
    
    with col2:
        # Grants by funder
        funder_counts = filtered_df.groupby('funder').size().reset_index(name='count')
        fig_funders = px.pie(
            funder_counts,
            values='count',
            names='funder',
            title="Grants by Funder"
        )
        st.plotly_chart(fig_funders, use_container_width=True)
    
    # Timeline visualization
    fig_timeline = px.scatter(
        filtered_df,
        x='deadline',
        y='match_score',
        size='amount_max',
        color='funder',
        hover_data=['title', 'amount_min', 'amount_max'],
        title="Grants Timeline (size = funding amount)",
        labels={'deadline': 'Deadline', 'match_score': 'Match Score'}
    )
    st.plotly_chart(fig_timeline, use_container_width=True)
    
    # Focus area breakdown
    focus_counts = filtered_df.groupby('focus_area').size().reset_index(name='count')
    focus_counts['focus_area'] = focus_counts['focus_area'].str.replace('_', ' ').str.title()
    fig_focus = px.bar(
        focus_counts,
        x='focus_area',
        y='count',
        title="Grants by Focus Area",
        labels={'focus_area': 'Focus Area', 'count': 'Number of Grants'},
        color_discrete_sequence=['#3b82f6']
    )
    fig_focus.update_xaxes(tickangle=-45)
    st.plotly_chart(fig_focus, use_container_width=True)

with tab3:
    st.header("ℹ️ About This Dashboard")
    
    st.markdown("""
    ### PATH Grants Discovery Platform
    
    This dashboard provides automated discovery and matching of grant opportunities specifically tailored for PATH's programs and capabilities.
    
    #### How It Works
    
    1. **Data Ingestion**: Grant opportunities are automatically pulled from Grants.gov and other funding databases
    2. **Smart Matching**: AI-powered scoring algorithm evaluates each grant against PATH's profile:
       - Focus area alignment
       - Budget fit
       - Geographic scope
       - Funder relationships
       - Technical capabilities
    3. **Real-time Updates**: Dashboard refreshes daily with new opportunities
    4. **Deadline Tracking**: Never miss an application window
    
    #### PATH Organization Profile
    
    - **Type**: 501(c)(3) Nonprofit
    - **Founded**: 1977
    - **HQ**: Seattle, WA
    - **Budget**: $300-400M annually
    - **Staff**: 1,600+ globally
    - **Operations**: 70+ countries
    
    #### Focus Areas
    """)
    
    for area in PATH_PROFILE.focus_areas:
        st.markdown(f"- {area.replace('_', ' ').title()}")
    
    st.markdown("""
    #### Major Funders
    """)
    
    for funder in PATH_PROFILE.major_funders:
        st.markdown(f"- {funder.replace('_', ' ').title()}")
    
    st.markdown("""
    ---
    
    **Built by**: VTKL AI  
    **Version**: 1.0 MVP  
    **Last Updated**: March 2026
    
    For questions or feature requests, contact: [info@vtkl.ai](mailto:info@vtkl.ai)
    """)

# Footer
st.markdown("---")
st.caption("PATH Grants Dashboard © 2026 · Data refreshed daily · Powered by VTKL AI")
