import streamlit as st
import plotly.express as px

st.set_page_config(
    page_title="Social Media Analytics",
    page_icon="📊",
    layout="wide"
)

# Professional Dashboard Header

st.caption("BUSINESS INTELLIGENCE | DATA ANALYTICS")

st.title("TikTok Engagement Intelligence")

st.markdown(
    """
    Explore audience engagement, compare content
    performance and evaluate machine learning models
    using 19,084 TikTok videos.
    """
)

st.markdown(
    "**Developed by Jigjeet Yoezer**  |  "
    "[GitHub Portfolio](https://github.com/jigjeet)"
)


# Import libraries
import pandas as pd
from pathlib import Path

# Load and prepare dataset
@st.cache_data
def load_data():
    path = Path(__file__).with_name("tiktok_dataset.xlsx")
    df = pd.read_excel(path)

    # Remove missing values
    df = df.dropna().copy()

    # Calculate engagement rate
    df["engagement_rate"] = (
        (df["video_like_count"] +
         df["video_comment_count"] +
         df["video_share_count"]) /
        df["video_view_count"]
    ) * 100

    return df

df = load_data()

# Sidebar filters
st.sidebar.title("📊 Analytics Hub")

st.sidebar.caption("TIKTOK INTELLIGENCE DASHBOARD")

st.sidebar.divider()

st.sidebar.header("🎛️ Dashboard Filters")

content = st.sidebar.selectbox(
    "Select Content Type",
    ["All", "claim", "opinion"]
)
st.sidebar.divider()

st.sidebar.subheader("Project Information")

st.sidebar.markdown("""
- **Dataset:** TikTok Engagement
- **Videos Analysed:** 19,084
- **Language:** Python
- **Visualisation:** Plotly
- **Machine Learning:** Scikit-learn
- **Framework:** Streamlit
""")

st.sidebar.divider()

st.sidebar.markdown("**Jigjeet Yoezer**")

st.sidebar.markdown(
    "[Visit GitHub Profile](https://github.com/jigjeet)"
)

st.sidebar.caption(
    "Educational portfolio project"
)
if content != "All":
    df = df[df["claim_status"] == content]

# Dashboard Navigation

tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "📊 Overview",
    "📈 Engagement",
    "🤖 Machine Learning",
    "🔮 Simulator",
    "💡 Strategy"
])

with tab1:
     # Performance Overview
    
    st.divider()
    
    st.subheader("📊 Performance Overview")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric(
            label="🎬 Total Videos",
            value=f"{len(df):,}",
            border=True
        )
    
    with col2:
        st.metric(
            label="📈 Average Engagement",
            value=f"{df['engagement_rate'].mean():.2f}%",
            border=True
        )
    
    with col3:
        st.metric(
            label="👁️ Average Views",
            value=f"{df['video_view_count'].mean():,.0f}",
            border=True
        )
    
    with col4:
        st.metric(
            label="❤️ Average Likes",
            value=f"{df['video_like_count'].mean():,.0f}",
            border=True
        )

# Executive Summary

    st.divider()

    st.subheader("📋 Executive Summary")

    total_videos = len(df)

    avg_engagement = df["engagement_rate"].mean()

    median_engagement = df["engagement_rate"].median()

    total_views = df["video_view_count"].sum()

    total_likes = df["video_like_count"].sum()

    total_shares = df["video_share_count"].sum()

    total_comments = df["video_comment_count"].sum()

    st.info(
        f"This analysis covers {total_videos:,} TikTok "
        f"videos, recording {total_views:,.0f} views "
        f"and {total_likes:,.0f} likes. "
        f"The average engagement rate is "
        f"{avg_engagement:.2f}%, with a median "
        f"engagement rate of {median_engagement:.2f}%. "
        f"These videos received {total_shares:,.0f} "
        f"shares and {total_comments:,.0f} comments."
    )
    # Key Analytical Finding

    if content == "All":

        content_avg = df.groupby(
            "claim_status"
        )["engagement_rate"].mean()

        difference = (
            content_avg["claim"] -
            content_avg["opinion"]
        )

        st.success(
            f"Key Finding: Claim-based videos recorded "
            f"{content_avg['claim']:.2f}% average "
            f"engagement compared with "
            f"{content_avg['opinion']:.2f}% for "
            f"opinion-based videos, a difference of "
            f"{difference:.2f} percentage points."
        )

    else:

        st.success(
            f"Selected content: {content.title()} | "
            f"Average engagement: "
            f"{avg_engagement:.2f}% | "
            f"Videos analysed: {total_videos:,}"
        )
        # Executive Dashboard Charts

    st.divider()

    left_col, right_col = st.columns(2)
    with left_col:

        st.subheader("📊 Content Performance")

        content_performance = (
            df.groupby("claim_status")
            ["engagement_rate"]
            .mean()
            .reset_index()
        )

        fig_content = px.bar(
            content_performance,
            x="claim_status",
            y="engagement_rate",
            color="claim_status",
            text="engagement_rate",
            color_discrete_map={
                "claim": "#00BFA5",
                "opinion": "#38BDF8"
            }
        )

        fig_content.update_traces(
            texttemplate="%{y:.2f}%",
            textposition="outside",
            hovertemplate=(
                "<b>%{x}</b><br>"
                "Engagement: %{y:.2f}%"
                "<extra></extra>"
            )
        )

        fig_content.update_layout(
            height=400,
            showlegend=False,
            xaxis_title="Content Type",
            yaxis_title="Average Engagement (%)",
            yaxis_range=[0, 50],
            bargap=0.35
        )

        st.plotly_chart(
            fig_content,
            use_container_width=True
        )
        with right_col:

            st.subheader("🎯 Engagement Breakdown")

            engagement_data = pd.DataFrame({
                "Interaction": [
                    "Likes",
                    "Comments",
                    "Shares"
                ],
                "Total": [
                    total_likes,
                    total_comments,
                    total_shares
                ]
            })

            fig_donut = px.pie(
                engagement_data,
                names="Interaction",
                values="Total",
                hole=0.6,
                color="Interaction",
                color_discrete_map={
                    "Likes": "#00BFA5",
                    "Comments": "#F59E0B",
                    "Shares": "#38BDF8"
                }
            )

            fig_donut.update_traces(
                textinfo="percent",
                textposition="outside",
                hovertemplate=(
                    "<b>%{label}</b><br>"
                    "Total: %{value:,.0f}<br>"
                    "Share: %{percent}"
                    "<extra></extra>"
                )
            )

            fig_donut.update_layout(
                height=400,
                legend=dict(
                    orientation="h",
                    x=0.5,
                    xanchor="center",
                    y=-0.1
                )
            )

            st.plotly_chart(
                fig_donut,
                use_container_width=True
            )
with tab2:
    # Engagement by verification status
    
    st.divider()
    
    st.subheader("📊 Engagement by Verification Status")
    
    verification_chart = (
        df.groupby("verified_status")
        .agg(
            Engagement=("engagement_rate", "mean"),
            Videos=("engagement_rate", "count")
        )
        .reset_index()
    )

    fig = px.bar(
        verification_chart,
        x="verified_status",
        y="Engagement",
        color="verified_status",
        text="Engagement",
        custom_data=["Videos"],
        color_discrete_map={
            "verified": "#00BFA5",
            "not verified": "#38BDF8"
        }
    )

    fig.update_traces(
        texttemplate="%{y:.2f}%",
        textposition="outside",
        hovertemplate=(
            "<b>%{x}</b><br>"
            "Engagement: %{y:.2f}%<br>"
            "Videos: %{customdata[0]:,}"
            "<extra></extra>"
        )
    )

    fig.update_layout(
        xaxis_title="Verification Status",
        yaxis_title="Average Engagement (%)",
        showlegend=False,
        height=400,
        bargap=0.4,
        yaxis_range=[0, 50]
    )

    st.plotly_chart(fig, use_container_width=True)
    
    
    # Dynamic Business Insights
    
    st.subheader("💡 Business Insights")
    
    if content == "All":
        st.info(
            "Unverified accounts recorded higher average "
            "engagement (33.48%) than verified accounts "
            "(28.91%). Differences in content mix help "
            "explain this overall gap."
        )
    
    elif content == "claim":
        st.success(
            "Claim-based videos recorded average engagement "
            "of 39.89%. Verified and unverified accounts "
            "showed similar engagement, with no statistically "
            "significant difference (p = 0.5935)."
        )
    
    elif content == "opinion":
        st.info(
            "Opinion-based videos recorded average engagement "
            "of 26.40%. Engagement was nearly identical "
            "between verified and unverified accounts "
            "(p = 0.976)."
        )
    
        # Engagement Distribution
    
    st.divider()
    
    st.subheader("📈 Engagement Rate Distribution")
    
    # Create engagement intervals
    bins = list(range(0, 101, 10))
    
    labels = [
        "0-10%", "10-20%", "20-30%",
        "30-40%", "40-50%", "50-60%",
        "60-70%", "70-80%", "80-90%",
        "90-100%"
    ]
    
    # Group engagement rates
    engagement_groups = pd.cut(
        df["engagement_rate"],
        bins=bins,
        labels=labels,
        include_lowest=True
    )
    
    # Count videos in each group
    distribution = (
        engagement_groups
        .value_counts()
        .reindex(labels, fill_value=0)
        .reset_index()
    )
    
    distribution.columns = [
        "Engagement Rate",
        "Number of Videos"
    ]
    
    # Display interactive chart
    # Calculate percentage contribution

    distribution["Percentage"] = (
        distribution["Number of Videos"] / len(df)
    ) * 100

    # Interactive distribution chart

    fig_dist = px.bar(
        distribution,
        x="Engagement Rate",
        y="Number of Videos",
        text="Number of Videos",
        custom_data=["Percentage"],
        category_orders={
            "Engagement Rate": labels
        },
        color_discrete_sequence=["#38BDF8"]
    )

    fig_dist.update_traces(
        texttemplate="%{y:,}",
        textposition="outside",
        cliponaxis=False,
        hovertemplate=(
            "<b>Engagement: %{x}</b><br>"
            "Videos: %{y:,}<br>"
            "Percentage: %{customdata[0]:.2f}%"
            "<extra></extra>"
        )
    )

    fig_dist.update_layout(
        height=450,
        bargap=0.25,
        xaxis_title="Engagement Rate (%)",
        yaxis_title="Number of Videos",
        showlegend=False
    )

    st.plotly_chart(
        fig_dist,
        use_container_width=True
    )
    
    
    # Identify the most common engagement range
    
    highest_group = distribution.loc[
        distribution["Number of Videos"].idxmax()
    ]
    
    st.info(
        f"The most common engagement range is "
        f"{highest_group['Engagement Rate']}, "
        f"containing {highest_group['Number of Videos']:,} videos."
    )  
with tab3:    

    # Machine Learning Model Comparison

    st.divider()

    st.subheader("🤖 Machine Learning Performance")

    st.caption(
        "Model evaluation based on 3,817 test videos "
        "across all content types. "
        "Sidebar filters do not affect these results."
    )

    # Create model comparison table

    model_results = pd.DataFrame({
        "Model": [
            "Linear Regression",
            "Random Forest"
        ],
        "MAE": [16.9336, 17.0389],
        "RMSE": [20.0987, 20.2494],
        "Training R²": [0.1016, 0.1130],
        "Testing R²": [0.1040, 0.0906]
    })

    model_results = model_results.set_index("Model")

    # Display results

    st.table(model_results)

    st.subheader("📊 Training vs Testing Performance")

    # Interactive Model Comparison

    model_chart = model_results.reset_index()

    fig_model = px.bar(
        model_chart,
        x="Model",
        y=["Training R²", "Testing R²"],
        barmode="group",
        color_discrete_sequence=[
            "#38BDF8",
            "#00BFA5"
        ],
        labels={
            "value": "R² Score",
            "variable": "Performance"
        }
    )

    fig_model.update_traces(
        texttemplate="%{y:.2%}",
        textposition="outside",
        hovertemplate=(
            "<b>%{x}</b><br>"
            "R² Score: %{y:.4f}<br>"
            "Explained variation: %{y:.2%}"
            "<extra>%{fullData.name}</extra>"
        )
    )

    fig_model.update_layout(
        height=450,
        xaxis_title="Machine Learning Model",
        yaxis_title="Explained Variation (%)",
        yaxis_tickformat=".0%",
        yaxis_range=[0, 0.15],
        bargap=0.3,
        legend_title="Performance"
    )

    st.plotly_chart(
        fig_model,
        use_container_width=True
    )

    st.subheader("🧠 Model Interpretation")

    st.info(
        "Linear Regression achieved the better testing "
        "performance, explaining 10.4% of engagement "
        "variation compared with 9.06% for Random Forest."
    )

    st.warning(
        "Both models have limited predictive power. "
        "Additional features such as audience size, "
        "posting time, trending audio and content topics "
        "could be investigated to improve predictions."
    )
# Interactive Prediction Simulator

st.divider()

st.subheader("🔮 Engagement Prediction Simulator")

st.write(
    "Select video characteristics to estimate "
    "the engagement rate."
)

col1, col2, col3 = st.columns(3)

with col1:
    duration = st.slider(
        "Video Duration (Seconds)",
        min_value=5,
        max_value=60,
        value=30
    )

with col2:
    verification = st.selectbox(
        "Account Verification",
        ["Not Verified", "Verified"]
    )

with col3:
    content_type = st.selectbox(
        "Video Content Type",
        ["Opinion", "Claim"]
    )
# Encode user inputs

verified_input = 1 if verification == "Verified" else 0

claim_input = 1 if content_type == "Claim" else 0

# Calculate estimated engagement

predicted_engagement = (
    26.107546
    + (0.0133 * duration)
    - (0.0763 * verified_input)
    + (13.4131 * claim_input)
)
# Display prediction results

st.metric(
    label="Predicted Engagement Rate",
    value=f"{predicted_engagement:.2f}%"
)

st.progress(
    min(max(predicted_engagement / 100, 0.0), 1.0)
)

st.caption(
    "Educational estimate using rounded regression "
    "coefficients. The model explains 10.4% of "
    "engagement variation and has an average absolute "
    "error of 16.93 percentage points."
)
with tab5:
    # Strategic Business Recommendations

    st.divider()

    st.header("🎯 Strategic Business Recommendations")

    st.caption(
        "Recommendations based on the analysis of "
        "19,084 TikTok videos across all content types."
    )

    col1, col2 = st.columns(2)

    with col1:

        st.subheader("📌 Content Strategy")

        st.info(
            "Claim-based content recorded 39.89% average "
            "engagement compared with 26.40% for opinions. "
            "Test informative, evidence-based content "
            "against opinion-based formats."
        )

        st.subheader("⏱️ Video Duration")

        st.info(
            "Video duration showed almost no linear "
            "correlation with engagement (r = 0.0102). "
            "Test different video lengths while monitoring "
            "audience retention and engagement."
        )

    with col2:

        st.subheader("✅ Account Verification")

        st.info(
            "Within each content category, verification "
            "showed no statistically significant engagement "
            "difference. Evaluate creators using their "
            "actual performance and audience relevance."
        )

        st.subheader("📈 Predictive Analytics")

        st.info(
            "The best model explained 10.4% of engagement "
            "variation. Investigate additional features "
            "such as posting time, audience demographics, "
            "hashtags and content topics."
        )# Dashboard Footer

    st.divider()

    st.markdown("### 👨‍💻 About the Developer")

    st.write("**Jigjeet Yoezer**")

    st.write(
        "Bachelor of Business Intelligence | "
        "Financial Engineering"
    )

    st.write("Business Schools of Bhutan")

    st.markdown(
        "[View GitHub Portfolio](https://github.com/jigjeet)"
    )

    st.caption(
        "Developed using Python, Pandas, Scikit-learn "
        "and Streamlit."
    )

    st.caption(
        "Educational analytics project. Findings are "
        "specific to the dataset and may not represent "
        "the wider TikTok platform."
    )