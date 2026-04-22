import streamlit as st
import numpy as np
import plotly.graph_objects as go
import math

# ==========================================
# Page Configuration & Styling
# ==========================================
st.set_page_config(
    page_title="Drilling_Mud_Pro | INTEQ Standard",
    page_icon="🛢️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for an impressive "Festival/Project" look
st.markdown("""
    <style>
    .main-title {
        font-size: 3.2rem;
        color: #0F172A;
        font-weight: 800;
        text-align: center;
        margin-bottom: 0px;
        font-family: 'Helvetica Neue', sans-serif;
    }
    .sub-title {
        font-size: 1.3rem;
        color: #3B82F6;
        text-align: center;
        margin-bottom: 30px;
        font-weight: 500;
    }
    .reference-text {
        font-size: 0.9rem;
        color: #64748B;
        text-align: center;
        font-style: italic;
        margin-bottom: 40px;
    }
    hr {
        margin-top: 1rem;
        margin-bottom: 1rem;
        border: 0;
        border-top: 1px solid #E2E8F0;
    }
    </style>
""", unsafe_allow_html=True)

# ==========================================
# Sidebar Navigation
# ==========================================
with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com/512/2115/2115960.png", width=90)
    st.title("Drilling_Mud_Pro")
    st.markdown("*Based on Industry Standards*")
    st.markdown("---")

    page = st.radio("Select Engineering Module:",
                    ["🏠 System Overview",
                     "💧 Hydrostatics & Buoyancy",
                     "📊 Advanced Rheology",
                     "🌊 Hydraulics & Hole Cleaning",
                     "⚖️ Mud Weighting"])

    st.markdown("---")
    st.success(
        "🎓 **Festival Tip:**\nShow the judges the **Advanced Rheology** tab. The comparison between Bingham Plastic and Power Law models demonstrates deep engineering understanding.")

# ==========================================
# PAGE 1: Overview
# ==========================================
if page == "🏠 System Overview":
    st.markdown('<div class="main-title">Drilling Fluid Engineering Dashboard</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub-title">Interactive fluid mechanics analysis for wellbore stability</div>',
                unsafe_allow_html=True)
    st.markdown(
        '<div class="reference-text">Formulas & Models referenced from the Baker Hughes INTEQ Fluid Facts Engineering Handbook</div>',
        unsafe_allow_html=True)

    st.image("https://images.unsplash.com/photo-1518709268805-4e9042af9f23?auto=format&fit=crop&w=1200&q=80",
             use_container_width=True)

    col1, col2 = st.columns(2)
    with col1:
        st.markdown("""
        ### 🎯 Project Objective
        This software provides real-time, interactive calculations for crucial drilling fluid (mud) parameters. In the oil and gas industry, optimal mud properties are essential for:
        * Maintaining wellbore stability.
        * Transporting rock cuttings to the surface.
        * Cooling and lubricating the drill bit.
        * Preventing formation fluid influx (blowouts).
        """)
    with col2:
        st.markdown("""
        ### 🛠️ Key Modules
        * **Hydrostatics & Buoyancy:** Calculates downhole pressures and drill string weight reduction.
        * **Advanced Rheology:** Models fluid flow behavior using both Bingham Plastic and Power Law algorithms.
        * **Hydraulics:** Computes annular velocity for efficient hole cleaning.
        * **Mud Weighting:** Mass-balance calculations for altering fluid density safely.
        """)

# ==========================================
# PAGE 2: Hydrostatics & Buoyancy
# ==========================================
elif page == "💧 Hydrostatics & Buoyancy":
    st.header("💧 Hydrostatic Pressure & Buoyancy Factor")
    st.markdown("Analyze the pressure exerted by the fluid column and how the mud buoys the drill string.")

    col1, col2 = st.columns([1, 1.5])

    with col1:
        st.subheader("Wellbore Parameters")
        mw = st.slider("Mud Weight (ppg)", min_value=8.0, max_value=20.0, value=12.5, step=0.1)
        tvd = st.number_input("True Vertical Depth - TVD (ft)", min_value=100, max_value=30000, value=12000, step=500)
        annular_loss = st.slider("Annular Pressure Loss (psi)", min_value=0, max_value=1000, value=350, step=10)

        # INTEQ Calculations
        hp = 0.052 * mw * tvd
        ecd = mw + (annular_loss / (0.052 * tvd))
        bf = (65.5 - mw) / 65.5  # 65.5 ppg is the density of steel

        st.markdown("---")
        st.subheader("Engineering Outputs")
        res1, res2 = st.columns(2)
        res1.metric(label="Hydrostatic Pressure", value=f"{hp:,.0f} psi")
        res2.metric(label="Calculated ECD", value=f"{ecd:.2f} ppg", delta=f"+{ecd - mw:.2f} ppg", delta_color="inverse")

        st.metric(label="Buoyancy Factor (Steel)", value=f"{bf:.4f}",
                  help="Multiply this by the drill string's weight in air to get its actual Hook Load in the mud.")

    with col2:
        # Interactive Depth Profile
        depths = np.linspace(0, tvd, 100)
        static_pressures = 0.052 * mw * depths
        dynamic_pressures = 0.052 * ecd * depths

        fig = go.Figure()
        fig.add_trace(go.Scatter(x=static_pressures, y=depths, mode='lines', name='Static HP',
                                 line=dict(color='#2563EB', width=3)))
        fig.add_trace(
            go.Scatter(x=dynamic_pressures, y=depths, mode='lines', name='Dynamic Pressure (ECD)', fill='tonextx',
                       fillcolor='rgba(239, 68, 68, 0.1)', line=dict(color='#EF4444', width=3, dash='dash')))

        fig.update_layout(
            title="Wellbore Pressure Profile",
            xaxis_title="Pressure (psi)",
            yaxis_title="Depth (ft)",
            yaxis=dict(autorange="reversed"),
            template="plotly_white",
            margin=dict(l=20, r=20, t=50, b=20),
            legend=dict(yanchor="bottom", y=0.05, xanchor="right", x=0.95)
        )
        st.plotly_chart(fig, use_container_width=True)

    with st.expander("📚 Show Mathematical Formulas (INTEQ Standard)"):
        st.latex(r"Hydrostatic\ Pressure\ (psi) = 0.052 \times MW \times TVD")
        st.latex(r"Equivalent\ Circulating\ Density\ (ECD) = MW + \frac{\Delta P_{ann}}{0.052 \times TVD}")
        st.latex(r"Buoyancy\ Factor\ (BF) = \frac{65.5 - MW}{65.5}")
        st.caption("*Where 65.5 ppg is the accepted density of carbon steel.*")

# ==========================================
# PAGE 3: Advanced Rheology (Bingham & Power Law)
# ==========================================
elif page == "📊 Advanced Rheology":
    st.header("📊 Fluid Rheology Models")
    st.markdown("Compare Bingham Plastic and Power Law models using Fann 35 Viscometer data.")

    col1, col2 = st.columns([1, 1.8])

    with col1:
        st.subheader("Fann Viscometer Dial Readings")
        theta_600 = st.slider("600 RPM Reading (θ600)", min_value=20, max_value=150, value=75)
        theta_300 = st.slider("300 RPM Reading (θ300)", min_value=10, max_value=100, value=50)

        if theta_300 >= theta_600:
            st.error("Error: 600 RPM reading must be strictly greater than 300 RPM reading.")
        else:
            # Bingham Plastic Calculations
            pv = theta_600 - theta_300
            yp = theta_300 - pv

            # Power Law Calculations (INTEQ Standard)
            n_val = 3.322 * math.log10(theta_600 / theta_300)
            k_val = (5.11 * theta_300) / (511 ** n_val)

            st.markdown("---")
            st.subheader("Bingham Plastic Model")
            st.metric("Plastic Viscosity (PV)", f"{pv} cP")
            st.metric("Yield Point (YP)", f"{yp} lb/100ft²")

            st.markdown("---")
            st.subheader("Power Law Model")
            st.metric("Flow Behavior Index (n)", f"{n_val:.3f}",
                      help="Degree of non-Newtonian behavior. n < 1 indicates shear thinning.")
            st.metric("Consistency Index (K)", f"{k_val:.3f} lb·s^n/100ft²", help="Fluid thickness indicator.")

    with col2:
        if theta_300 < theta_600:
            # Shear Rates corresponding to standard Fann RPMs (1.702 * RPM)
            rpm_values = np.linspace(0, 600, 100)
            shear_rates = rpm_values * 1.702

            # 1. Bingham Plastic Curve: Tau = YP + PV * (RPM / 300)
            # Using exact standard conversions for the plot
            bp_shear_stresses = yp + pv * (shear_rates / 511)

            # 2. Power Law Curve: Tau = K * (Shear Rate)^n
            pl_shear_stresses = (k_val / 5.11) * (shear_rates ** n_val)

            # Data Points (Dial Readings converted to standard units)
            dial_x = [300 * 1.702, 600 * 1.702]
            dial_y = [theta_300, theta_600]

            fig2 = go.Figure()
            # Plot Bingham
            fig2.add_trace(go.Scatter(x=shear_rates, y=bp_shear_stresses, mode='lines', name='Bingham Plastic',
                                      line=dict(color='#94A3B8', width=2, dash='dash')))
            # Plot Power Law
            fig2.add_trace(
                go.Scatter(x=shear_rates, y=pl_shear_stresses, mode='lines', name='Power Law (More Accurate)',
                           line=dict(color='#059669', width=3)))
            # Plot Actual Readings
            fig2.add_trace(go.Scatter(x=dial_x, y=dial_y, mode='markers', name='Fann Readings',
                                      marker=dict(size=12, color='#1E40AF', symbol='diamond')))

            fig2.update_layout(
                title="Rheogram: Model Comparison",
                xaxis_title="Shear Rate (sec⁻¹)",
                yaxis_title="Shear Stress (lb/100ft² eq.)",
                template="plotly_white",
                legend=dict(x=0.02, y=0.98)
            )
            st.plotly_chart(fig2, use_container_width=True)

    with st.expander("📚 Show Mathematical Formulas (INTEQ Standard)"):
        st.markdown("**Bingham Plastic:**")
        st.latex(r"PV\ (cP) = \theta_{600} - \theta_{300} \quad \text{and} \quad YP = \theta_{300} - PV")
        st.markdown("**Power Law:**")
        st.latex(r"n = 3.322 \times \log_{10}\left(\frac{\theta_{600}}{\theta_{300}}\right)")
        st.latex(r"K = \frac{5.11 \times \theta_{300}}{511^n}")

# ==========================================
# PAGE 4: Hydraulics & Hole Cleaning
# ==========================================
elif page == "🌊 Hydraulics & Hole Cleaning":
    st.header("🌊 Hydraulics & Annular Velocity")
    st.markdown(
        "Ensure flow rates are sufficient to lift rock cuttings to the surface without causing wellbore erosion.")

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Well Geometry & Pump Data")
        flow_rate = st.slider("Pump Flow Rate - Q (gpm)", min_value=100, max_value=1200, value=600, step=10)
        hole_size = st.number_input("Open Hole Diameter (inches)", value=8.5, step=0.125)
        pipe_size = st.number_input("Drill Pipe Outer Diameter (inches)", value=5.0, step=0.125)

        if pipe_size >= hole_size:
            st.error("Error: Pipe diameter must be smaller than hole diameter.")
        else:
            # Annular Velocity Calculation
            av = (24.5 * flow_rate) / ((hole_size ** 2) - (pipe_size ** 2))

            st.markdown("---")
            st.subheader("Hydraulic Results")
            st.metric("Annular Velocity (AV)", f"{av:.1f} ft/min")

            # Hole cleaning rule of thumb
            if av < 100:
                st.warning("⚠️ AV is below 100 ft/min. Risk of poor hole cleaning and stuck pipe.")
            elif av > 200:
                st.warning("⚠️ AV is above 200 ft/min. Risk of formation erosion (washout).")
            else:
                st.success("✅ AV is within optimal range (100 - 200 ft/min) for standard drilling.")

    with col2:
        # Visualizing the Annulus
        fig3 = go.Figure()

        # Draw Hole
        fig3.add_shape(type="circle", x0=-hole_size / 2, y0=-hole_size / 2, x1=hole_size / 2, y1=hole_size / 2,
                       line_color="#475569", fillcolor="#94A3B8")

        # Draw Pipe
        fig3.add_shape(type="circle", x0=-pipe_size / 2, y0=-pipe_size / 2, x1=pipe_size / 2, y1=pipe_size / 2,
                       line_color="#1E293B", fillcolor="#F8FAFC")

        fig3.update_layout(
            title="Cross-Sectional View of Annulus",
            xaxis=dict(range=[-10, 10], visible=False),
            yaxis=dict(range=[-10, 10], visible=False),
            width=400, height=400,
            showlegend=False,
            template="plotly_white",
            annotations=[
                dict(x=0, y=hole_size / 2 + 1, text=f"Hole: {hole_size}\"", showarrow=False,
                     font=dict(color="#475569", size=14)),
                dict(x=0, y=0, text=f"Pipe: {pipe_size}\"", showarrow=False, font=dict(color="#1E293B", size=14)),
                dict(x=0, y=-hole_size / 2 - 1.5, text=f"Mud flows up the grey area at {av:.0f} ft/min",
                     showarrow=False, font=dict(color="#059669", size=14, weight="bold"))
            ]
        )
        st.plotly_chart(fig3, use_container_width=True)

    with st.expander("📚 Show Mathematical Formulas (INTEQ Standard)"):
        st.latex(r"Annular\ Velocity\ (ft/min) = \frac{24.5 \times Q}{D_h^2 - D_p^2}")
        st.caption("*Where Q is flow rate in gpm, D_h is hole diameter (in), and D_p is pipe diameter (in).*")

# ==========================================
# PAGE 5: Mud Weighting
# ==========================================
elif page == "⚖️ Mud Weighting":
    st.header("⚖️ Mass Balance & Barite Weight-Up")
    st.markdown("Calculate precise chemical additions to alter mud density.")

    col1, col2, col3 = st.columns(3)

    with col1:
        v1 = st.number_input("Initial Mud Volume (bbl)", min_value=10, max_value=5000, value=1000, step=50)
    with col2:
        mw1 = st.number_input("Current Mud Weight (ppg)", min_value=8.0, max_value=18.0, value=10.0, step=0.1)
    with col3:
        mw2 = st.number_input("Target Mud Weight (ppg)", min_value=8.1, max_value=20.0, value=12.0, step=0.1)

    st.markdown("---")

    if mw2 <= mw1:
        st.warning("⚠️ Target Mud Weight must be greater than Current Mud Weight for a 'Weight Up' operation.")
    else:
        # INTEQ Formula for Barite (Assuming SG = 4.2)
        sacks_per_100 = 1490 * (mw2 - mw1) / (35 - mw2)
        total_sacks = sacks_per_100 * (v1 / 100)
        vol_increase = total_sacks * 0.067  # 1 sack = 0.067 bbl volume
        final_volume = v1 + vol_increase

        res1, res2, res3 = st.columns(3)
        res1.metric("Barite Required", f"{total_sacks:,.0f} sacks", help="Standard 100 lb sacks")
        res2.metric("Total Weight to Add", f"{(total_sacks * 100):,.0f} lbs")
        res3.metric("Final Mud Volume", f"{final_volume:,.1f} bbl", delta=f"+{vol_increase:.1f} bbl", delta_color="off")

        # Donut Chart
        fig4 = go.Figure(data=[go.Pie(labels=['Original Volume', 'Added Barite Volume'],
                                      values=[v1, vol_increase], hole=.5,
                                      marker_colors=['#3B82F6', '#64748B'])])
        fig4.update_layout(title_text="Volume Expansion Effect", margin=dict(t=50, b=20, l=20, r=20))

        _, center_col, _ = st.columns([1, 2, 1])
        with center_col:
            st.plotly_chart(fig4, use_container_width=True)

    with st.expander("📚 Show Mathematical Formulas (INTEQ Standard)"):
        st.latex(r"Barite\ (sacks/100bbl) = \frac{1490 \times (MW_2 - MW_1)}{35 - MW_2}")
        st.caption("*Based on Barite Specific Gravity of 4.2 (approx 35 ppg) and 100 lb per sack.*")