import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from db import load_data 

# --------------------------------------------------
# PAGE CONFIG
# --------------------------------------------------
st.set_page_config(
    page_title="Hospital No-Shows: Utilization & Revenue Exposure",
    page_icon="🏥",
    layout="wide"
)

# --------------------------------------------------
# LOAD DATA (SQL VIEWS)
# --------------------------------------------------
df_kpi = load_data("SELECT * FROM vw_no_show_summary_kpi")
df_hour = load_data("SELECT * FROM vw_no_show_by_hour")
df_doctor = load_data("SELECT * FROM vw_doctor_no_show_impact")
df_billing = load_data("SELECT * FROM vw_billing_exposure_summary")
df_fin_kpi = load_data("SELECT * FROM vw_financial_kpi")
df_base = load_data("SELECT * FROM vw_appointments_base LIMIT 10")

# Calculations for metrics
total_appts = int(df_kpi.total_appointments[0])
total_noshows = int(df_kpi.total_no_shows[0])
noshow_rate = df_kpi.no_show_rate_pct[0]
avg_bill = df_fin_kpi['avg_billing_per_visit'][0]
total_exposure = df_fin_kpi['revenue_exposure'][0]

# --------------------------------------------------
# SIDEBAR INTERFACE
# --------------------------------------------------
if "page" not in st.session_state:
    st.session_state.page = "🏠 Overview"

st.sidebar.markdown("")
st.sidebar.markdown("")
st.sidebar.markdown("# Dashboard Navigation")

if st.sidebar.button("🏠 Overview", use_container_width=True):
    st.session_state.page = "🏠 Overview"

if st.sidebar.button("🕒 Operational Patterns", use_container_width=True):
    st.session_state.page = "🕒 Operational Patterns"

if st.sidebar.button("👨‍⚕️ Clinical Impact", use_container_width=True):
    st.session_state.page = "👨‍⚕️ Clinical Impact"

if st.sidebar.button("💰 Financial Exposure", use_container_width=True):
    st.session_state.page = "💰 Financial Exposure"

if st.sidebar.button("🚀 Strategy & Impact Simulation", use_container_width=True):
    st.session_state.page = "🚀 Strategy & Impact Simulation"

if st.sidebar.button("📌 Support Actions", use_container_width=True):
    st.session_state.page = "📌 Support Actions"

st.sidebar.markdown("")
st.sidebar.markdown("")
st.sidebar.markdown("")
st.sidebar.markdown("")
st.sidebar.markdown("")
st.sidebar.markdown("")
st.sidebar.markdown("")
st.sidebar.markdown("")
st.sidebar.markdown("")
st.sidebar.markdown("")
st.sidebar.markdown("")
st.sidebar.markdown("")
st.sidebar.markdown("")
st.sidebar.markdown("")
st.sidebar.markdown("")
st.sidebar.markdown("")
st.sidebar.caption("© 2026 Shirin Fathima T. All Rights Reserved")

page = st.session_state.page
# --------------------------------------------------
# MAIN INTERFACE
# --------------------------------------------------

# OVERVIEW TAB
if page == "🏠 Overview":

    # TITLE
    st.title("Hospital No-Shows: Utilization & Revenue Exposure")
    st.markdown("---")

    left, right = st.columns([1, 2])
    with left:
        # c1, c2 = st.columns([5, 1])
        # with c1:
        st.image("assets/ops_banner.png", width=400)

    with right:
        st.markdown("## Executive Summary")
        st.markdown("""
        Hospital appointment no-shows represent a persistent operational challenge, reducing available clinical capacity
        and contributing to delays in revenue realization. This analysis evaluates the scale of missed appointments,
        identifies time-based operational risk patterns, measures provider-level utilization impact, and quantifies
        associated billing exposure to support evidence-based administrative decision-making.

        - No-shows cause **schedule fragmentation**, reducing clinical utilization.
        - Missed visits increase **administrative workload** through rescheduling and follow-ups.
        """)
        
    st.markdown("---")

    # KPI ROW
    k1, k2, k3, k4, k5 = st.columns(5)
    k1.metric("Total Appointments", f"{total_appts:,}")
    k2.metric("Total No-Shows", f"{total_noshows:,}")
    k3.metric("No-Show Rate", f"{noshow_rate:.1f}%")
    k4.metric("Avg Billing per Visit", f"${avg_bill:,.2f}")
    k5.metric("Revenue Exposure", f"${total_exposure/1000:.1f}k")

    st.markdown("")

    i1, i2, i3 = st.columns(3)

    with i1:
        st.info(
            f"**Capacity Loss:** Out of **{total_appts:,}** scheduled appointments, "
            f"*{total_noshows:,}* resulted in no-shows (*{noshow_rate:.1f}%*), "
            "directly reducing available clinical capacity."
        )

    with i2:
        st.warning(
            f"**Utilization Impact:** A *{noshow_rate:.0f}%* missed-appointment rate "
            "creates measurable scheduling inefficiencies across clinical time slots."
        )

    with i3:
        st.error(
            f"**Revenue Exposure:** Billing records indicate  "
            f"*${total_exposure/1000:.1f}K* in pending or failed payment exposure "
            "linked to appointment outcomes."
        )


    st.markdown("---")

    # PRIMARY OBJECTIVE
    st.markdown("""
    ### 🎯 Primary Objective
    This analysis addresses critical operational gaps caused by patient no-shows. 
    By leveraging SQL views to process appointment, clinical, and billing data, we aim to:

    • **Quantify** the exact scale of lost clinical capacity  
    • **Identify** high-risk time windows for administrative focus  
    • **Assess** the financial exposure in the billing pipeline
    """)

    # DATA PREVIEW
    with st.expander("📂 View Hospital Operational Records"):
        st.dataframe(df_base, use_container_width=True, hide_index=True)

# OPERATIONAL PATTERNS
elif page == "🕒 Operational Patterns":
    st.markdown("## When are we most vulnerable?")
    st.info("Insight: No-shows peak in early mornings (8-10 AM) and late afternoons.")

    def hour_to_clock(h):
        h = int(h)
        if h == 0:
            return "12:00 AM"
        elif h < 12:
            return f"{h}:00 AM"
        elif h == 12:
            return "12:00 PM"
        else:
            return f"{h-12}:00 PM"


    df_hour["hour_label"] = df_hour["appointment_hour"].apply(hour_to_clock)
    with st.container():
        fig_hour = px.line(
            df_hour,
            x="appointment_hour",
            y="no_show_rate_pct",
            markers=True,
            text=df_hour["no_show_rate_pct"].round(0), 
            color_discrete_sequence=["#3b82f6"], 
            labels={
                "appointment_hour": "Time of Day",
                "no_show_rate_pct": "No-Show Rate (%)"
            }
        )

        fig_hour.update_traces(
            line=dict(width=4),       
            marker=dict(size=24),
            textfont=dict(size=12,color='white',family='Arial Black')
        )

        fig_hour.update_layout(
            xaxis=dict(
                tickmode="array",
                tickvals=df_hour["appointment_hour"],
                ticktext=df_hour["hour_label"]
            ),
            
            height=400
        )
        st.plotly_chart(fig_hour, use_container_width=True)
    
    df_hour_display = df_hour.copy()

    df_hour_display["Time of Day"] = df_hour_display["appointment_hour"].apply(hour_to_clock)

    df_hour_display = df_hour_display[[
        "Time of Day",
        "total_appointments",
        "no_shows",
        "no_show_rate_pct"
    ]]

    df_hour_display = df_hour_display.sort_values(
        by="Time of Day",
        key=lambda x: df_hour["appointment_hour"]
    )   

    with st.expander("📊 View Hourly Performance Breakdown"):
        st.dataframe(df_hour_display, use_container_width=True, hide_index=True)

# CLINICAL IMPACT
elif page == "👨‍⚕️ Clinical Impact":
    st.markdown("## Doctor-Level Capacity Loss")
    st.info(f"Insight: Capacity loss is uneven. {df_doctor.iloc[0]['doctor_name']} faces the highest loss.")
    df_doctor_sorted = df_doctor.sort_values(
        by="lost_capacity_pct",
        ascending=False
    )

    fig_doctor = px.bar(
        df_doctor_sorted,
        x="lost_capacity_pct",
        y="doctor_name",
        orientation="h",
        text=df_doctor_sorted["lost_capacity_pct"].round(1),
        color_discrete_sequence=["#3b82f6"], 
        labels={
            "lost_capacity_pct": "Lost Capacity (%)",
            "doctor_name": "Doctor"
        }
    )

    fig_doctor.update_layout(
        height=450,
        yaxis=dict(autorange="reversed")
    )
    st.plotly_chart(fig_doctor, use_container_width=True)
    with st.expander("👨‍⚕️ View Individual Provider Metrics"):
        st.dataframe(df_doctor, use_container_width=True, hide_index=True)

# FINANCIAL EXPOSURE
elif page == "💰 Financial Exposure":
    st.markdown("## Current Revenue Realization Risk")
    st.info("Insight: Failed and pending payments represent revenue exposure linked to no-show outcomes.")
    with st.container():
        bill_sum = df_billing.groupby("payment_status")["total_amount"].sum().to_dict()
        total_p = sum(bill_sum.values())
        fig_waterfall = go.Figure(go.Waterfall(
            orientation="v", measure=["absolute", "relative", "relative", "total"],
            x=["Total Potential", "Failed", "Pending", "Actual Collected"],
            y=[total_p, -bill_sum.get('Failed',0), -bill_sum.get('Pending',0), bill_sum.get('Paid',0)],
            decreasing={"marker": {"color": "#ef4444"}}, totals={"marker": {"color": "#3b82f6"}}
        ))
        fig_waterfall.update_layout(margin=dict(t=0, b=0))
        st.plotly_chart(fig_waterfall, use_container_width=True)

    with st.expander("💰 View Billing Status Details"):
        st.dataframe(df_billing, use_container_width=True, hide_index=True)

# STRATEGY & ROI
elif page == "🚀 Strategy & Impact Simulation":
    st.markdown("## Simulated Strategy & ROI Projection")
    st.info(
        "##### This is a simulation assuming reclaimed slots are fully utilized. "
        "It represents potential value, not guaranteed recovery."
        )
    st.markdown("---")

    with st.container():
        top_left, top_right = st.columns([1.5, 1.5])

        # LEFT — slider
        with top_left:
            reduction_val = st.select_slider(
                "Select Target No-Show Reduction (%)",
                options=[0, 10, 20, 30, 40, 50, 75, 100],
                value=20
            )

            recovered_slots = int(total_noshows * (reduction_val / 100))
            projected_recovery = recovered_slots * avg_bill

        # RIGHT — KPIs
        with top_right:
            r1, r2, r3 = st.columns(3)
            r1.metric("Recovered Slots", recovered_slots)
            r2.metric("Remaining No-Shows", total_noshows - recovered_slots)
            r3.metric("Projected Recovery", f"${projected_recovery:,.0f}")

        st.markdown("---")

        # st.success(f"**Action Plan:** A {reduction_val}% reduction reclaims {recovered_slots} slots, targeting ${projected_recovery:,.2f} in value.")
        fig_roi = go.Figure(go.Waterfall(
            x=["Current No-Shows", "Reduction", "Remaining"],
            y=[total_noshows, -recovered_slots, total_noshows - recovered_slots],
            measure=["absolute", "relative", "total"],

            increasing={"marker": {"color": "#ef4444"}},   
            decreasing={"marker": {"color": "#22c55e"}},  
            totals={"marker": {"color": "#802c2c"}}      
        ))

        fig_roi.update_layout(
            height=420,
            margin=dict(t=20, b=0),
            yaxis_title="Number of No-Shows"
        )

        st.plotly_chart(fig_roi, use_container_width=True)

        
    with st.expander("📈 View Projection Logic & KPI Summary"):
        st.dataframe(df_kpi, use_container_width=True, hide_index=True)

elif page == "📌 Support Actions":

    st.markdown("## Recommended Operational Action Areas")
    st.image("assets/recommendation_banner.png", width=1200)

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        <div style="background-color:#1f3d2b;padding:18px;border-radius:10px">
        <b>Target High-Risk Time Windows</b><br>
        Focus reminder calls & confirmations for early-morning & afternoon slots.
        </div>
        """, unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)

        st.markdown("""
        <div style="background-color:#3a3a1d;padding:18px;border-radius:10px">
        <b>Monitor Provider Capacity Loss</b><br>
        Track doctors with high no-show impact and review scheduling density.
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div style="background-color:#1f2f45;padding:18px;border-radius:10px">
        <b>Strengthen Reminder Workflows</b><br>
        Improve SMS, call, and email confirmation systems.
        </div>
        """, unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)

        st.markdown("""
        <div style="background-color:#4a2626;padding:18px;border-radius:10px">
        <b>Prioritize Billing Follow-Ups</b><br>
        Accelerate follow-ups for pending and failed billing cases.
        </div>
        """, unsafe_allow_html=True)
