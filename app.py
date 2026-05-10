import streamlit as st

# Set page title and icon
st.set_page_config(page_title="ME Unit Hub | Bilal", page_icon="⚙️")

# --- CUSTOM CSS FOR MECHANICAL THEME ---
st.markdown("""
    <style>
    /* Main background */
    .stApp {
        background: linear-gradient(rgba(0, 0, 0, 0.7), rgba(0, 0, 0, 0.7)), 
                    url("https://www.transparenttextures.com/patterns/carbon-fibre.png");
        background-color: #2b2d31;
        color: #e0e0e0;
    }
    
    /* Headers */
    h1, h2, h3 {
        color: #ffa500 !important; /* Industrial Orange */
        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
        text-transform: uppercase;
        letter-spacing: 2px;
    }

    /* Sidebar styling */
    [data-testid="stSidebar"] {
        background-color: #1a1a1a;
        border-right: 2px solid #ffa500;
    }

    /* Buttons and Inputs */
    .stButton>button {
        background-color: #ffa500;
        color: black;
        border-radius: 5px;
        font-weight: bold;
    }
    
    /* Custom Info Box */
    .info-box {
        background-color: #333;
        padding: 15px;
        border-left: 5px solid #ffa500;
        border-radius: 5px;
        margin-bottom: 20px;
    }
    </style>
    """, unsafe_allow_html=True)

# --- HEADER SECTION ---
st.title("⚙️ Mechanical Unit Converter & Density Checker")

# Clear display of Name and Roll Number
st.markdown(f"""
<div class="info-box">
    <h3 style="margin:0;">Developer Profile</h3>
    <p style="margin:0; font-size: 1.2rem;"><b>Name:</b> Muhammad Bilal</p>
    <p style="margin:0; font-size: 1.2rem;"><b>Roll Number:</b> 25-ME-124</p>
</div>
""", unsafe_allow_html=True)

# --- SIDEBAR NAVIGATION ---
st.sidebar.title("Navigation")
app_mode = st.sidebar.selectbox("Choose the tool:", ["Unit Converter", "Material Density Checker"])

# --- TOOL 1: UNIT CONVERTER ---
if app_mode == "Unit Converter":
    st.header("🔄 Precision Unit Converter")
    
    category = st.selectbox("Select Dimension", ["Pressure", "Power", "Force", "Torque"])
    val = st.number_input("Enter Value to Convert", value=1.0)
    
    col1, col2 = st.columns(2)

    if category == "Pressure":
        with col1: st.metric("Pascal (Pa)", f"{val * 100000:,.0f}" if val else "0")
        with col2: st.metric("PSI (lb/in²)", f"{val * 14.5038:.2f}")
        st.caption("Input assumed in **Bar**")

    elif category == "Power":
        with col1: st.metric("Kilowatts (kW)", f"{val * 0.7457:.3f}")
        with col2: st.metric("BTU/hr", f"{val * 2544.43:,.0f}")
        st.caption("Input assumed in **Horsepower (HP)**")

    elif category == "Force":
        with col1: st.metric("Newton (N)", f"{val * 4.44822:.2f}")
        with col2: st.metric("Kilo-pound (kip)", f"{val / 1000:.3f}")
        st.caption("Input assumed in **Pound-force (lbf)**")
        
    elif category == "Torque":
        with col1: st.metric("Newton-Meter (N-m)", f"{val * 1.3558:.2f}")
        with col2: st.metric("Inch-Pounds (in-lb)", f"{val * 12:.1f}")
        st.caption("Input assumed in **Foot-Pounds (ft-lb)**")

# --- TOOL 2: DENSITY CHECKER ---
else:
    st.header("⚖️ Material Density Database")
    
    materials = {
        "Steel (Mild)": 7850,
        "Stainless Steel (304)": 8000,
        "Aluminum (6061)": 2700,
        "Copper": 8960,
        "Cast Iron": 7200,
        "Titanium": 4500,
        "Brass": 8500
    }
    
    selected_material = st.selectbox("Select an Engineering Material", list(materials.keys()))
    density = materials[selected_material]
    
    st.subheader(f"Density of {selected_material}")
    st.write(f"The standard density is **{density} kg/m³**.")
    
    # Simple Mass Calculator based on Density
    st.divider()
    st.write("### 📏 Quick Mass Calculator")
    volume = st.number_input("Enter Volume of Material (m³)", min_value=0.0, value=0.1)
    total_mass = volume * density
    st.success(f"The calculated mass for {volume} m³ is **{total_mass:,.2f} kg**")

# --- FOOTER ---
st.sidebar.markdown("---")
st.sidebar.write("🔩 *Mechanical Engineering Toolbox v1.0*")
