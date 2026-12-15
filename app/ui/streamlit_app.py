import streamlit as st
import requests
import pandas as pd
from pathlib import Path

API_URL = "https://smart-retail-app-0wxq.onrender.com"

# ==========================================
# PAGE CONFIG & CUSTOM CSS
# ==========================================
st.set_page_config(
    page_title="Smart Retail Intelligence",
    page_icon="🛍️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Inject custom CSS for a polished look
def local_css(file_name):
    with open(file_name) as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# Resolve the path relative to the current file
css_path = Path(__file__).parent / "style.css"
if css_path.exists():
    local_css(css_path)
else:
    st.warning("CSS file not found. Please ensure style.css is in the same folder.")

# Common Lists
BRAZILIAN_STATES = [
    "AC", "AL", "AP", "AM", "BA", "CE", "DF", "ES", "GO", "MA", 
    "MT", "MS", "MG", "PA", "PB", "PR", "PE", "PI", "RJ", "RN", 
    "RS", "RO", "RR", "SC", "SP", "SE", "TO"
]

CATEGORIES = [
    "health_beauty", "bed_bath_table", "sports_leisure", "furniture_decor",
    "computers_accessories", "housewares", "watches_gifts", "telephony",
    "garden_tools", "auto", "toys", "cool_stuff", "perfumery",
    "baby", "electronics", "stationery", "fashion_bags_accessories",
    "pet_shop", "office_furniture", "unknown"
]

# ==========================================
# SIDEBAR NAVIGATION
# ==========================================
# SIDEBAR NAVIGATION
# ==========================================
with st.sidebar:
    # Added the image tag inside the title container
    st.markdown("""
        <div class="sidebar-header">
            <div class="sidebar-title-container">
                <img src="https://cdn-icons-png.flaticon.com/512/3081/3081559.png" class="sidebar-icon" alt="icon">
                <span>Smart Retail AI</span>
            </div>
        </div>
    """, unsafe_allow_html=True)
    
    # Navigation Menu
    nav_items = [
        "🏠 Home",
        "🚚 Late Delivery Risk",
        "⏱️ Delivery Duration",
        "📝 Review Intelligence",
        "📈 Sales Forecast",
        "👥 Customer Segments",
    ]

    if "page" not in st.session_state:
        st.session_state.page = "🏠 Home"

    page = st.session_state.page
    for index, item in enumerate(nav_items):
        if st.button(
            item,
            key=f"nav_{index}",
            type="primary" if page == item else "secondary",
            use_container_width=True,
        ):
            st.session_state.page = item
            page = item
    
    # Spacer
    st.markdown("<br><br><br><br><br><br>", unsafe_allow_html=True)
    
    # Footer
    st.markdown("""
        <div class="sidebar-footer">
            <p>System Status: <span class="status-dot">● Online</span></p>
            <p>5 Models Loaded</p>
            <p>v1.0.0</p>
        </div>
    """, unsafe_allow_html=True)

# ==========================================
# PAGE 1: HOME
# ==========================================
if page == "🏠 Home":
    st.markdown('<div class="main-title">Smart Retail Intelligence Platform 🛍️</div>', unsafe_allow_html=True)
    
    st.markdown("""
    Welcome to the Olist Retail Intelligence Dashboard. 
    This application provides **real-time machine learning inferences** for e-commerce operations.
    """)
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.info("### 🚚 Late Delivery\nPredict the probability of an order arriving late to prevent customer dissatisfaction.")
    with col2:
        st.success("### ⏱️ Delivery Duration\nEstimate the exact number of days an order will take to reach the customer.")
    with col3:
        st.warning("### 📝 Review Intelligence\nAnalyze customer sentiment instantly using Classical NLP models.")
        
    st.divider()
    
    st.subheader("System Status")
    try:
        response = requests.get(f"{API_URL}/health", timeout=3)
        if response.status_code == 200:
            st.success("✅ FastAPI Backend is Online and Models are Loaded")
            with st.expander("View Loaded Models"):
                st.json(response.json())
        else:
            st.error("❌ Backend returned an error.")
    except requests.exceptions.ConnectionError:
        st.error("❌ Cannot connect to FastAPI Backend. Is it running on port 3121?")

# ==========================================
# PAGE 2: LATE DELIVERY RISK
# ==========================================
elif page == "🚚 Late Delivery Risk":
    st.title("🚚 Late Delivery Risk Prediction")
    st.markdown("Calculate the probability of an order being delivered late.")
    
    with st.form("late_delivery_form"):
        st.subheader("Order Details")
        col1, col2 = st.columns(2)
        
        with col1:
            est_days = st.number_input("Estimated Lead Days", min_value=1, max_value=180, value=15)
            price = st.number_input("Total Item Price (R$)", min_value=0.0, value=120.0)
            freight = st.number_input("Total Freight Value (R$)", min_value=0.0, value=15.0)
            items = st.number_input("Total Items", min_value=1, value=1)
            payment = st.number_input("Total Payment Value (R$)", min_value=0.0, value=135.0)
            installments = st.number_input("Max Installments", min_value=1, value=2)
            
        with col2:
            month = st.selectbox("Purchase Month", list(range(1, 13)), index=5)
            dow = st.selectbox("Purchase Day of Week (0=Mon, 6=Sun)", list(range(7)), index=2)
            hour = st.slider("Purchase Hour", 0, 23, 14)
            cat = st.selectbox("Product Category", CATEGORIES, index=0)
            seller_state = st.selectbox("Seller State", BRAZILIAN_STATES, index=24)
            cust_state = st.selectbox("Customer State", BRAZILIAN_STATES, index=18)
            pay_type = st.selectbox("Payment Type", ["credit_card", "boleto", "voucher", "debit_card"])
            
        submit_btn = st.form_submit_button("Predict Late Risk 🔍", use_container_width=True)
        
    if submit_btn:
        payload = {
            "estimated_lead_days": est_days, "total_item_price": price, "total_freight_value": freight,
            "total_items": items, "total_payment_value": payment, "max_installments": installments,
            "purchase_month": month, "purchase_day_of_week": dow, "purchase_hour": hour,
            "primary_product_category": cat, "primary_seller_state": seller_state,
            "customer_state": cust_state, "primary_payment_type": pay_type
        }
        
        with st.spinner("Calculating risk..."):
            try:
                response = requests.post(f"{API_URL}/predict/late-delivery", json=payload, timeout=10)
                if response.status_code == 200:
                    result = response.json()
                    st.divider()
                    if result['risk_label'] == "HIGH RISK":
                        st.error("⚠️ **HIGH RISK** of Late Delivery")
                    else:
                        st.success("✅ **LOW RISK** of Late Delivery")
                        
                    st.metric(label="Probability of Late Delivery", value=f"{result['late_delivery_probability']:.2%}")
                else:
                    st.error(f"API Error: {response.text}")
            except Exception as e:
                st.error(f"Connection Error: {e}")

# ==========================================
# PAGE 3: DELIVERY DURATION
# ==========================================
elif page == "⏱️ Delivery Duration":
    st.title("⏱️ Delivery Duration Estimation")
    st.markdown("Estimate the exact number of days an order will take to reach the customer.")
    
    with st.form("duration_form"):
        st.subheader("Order Details")
        col1, col2 = st.columns(2)
        with col1:
            d_price = st.number_input("Total Item Price (R$)", min_value=0.0, value=120.0, key="d_price")
            d_freight = st.number_input("Total Freight Value (R$)", min_value=0.0, value=15.0, key="d_freight")
            d_items = st.number_input("Total Items", min_value=1, value=1, key="d_items")
            d_month = st.selectbox("Purchase Month", list(range(1, 13)), index=5, key="d_month")
            d_weekday = st.selectbox("Purchase Weekday (0=Mon, 6=Sun)", list(range(7)), index=2, key="d_weekday")
            d_day = st.slider("Purchase Day", 1, 31, 15, key="d_day")
            
        with col2:
            d_payment = st.number_input("Total Payment Value (R$)", min_value=0.0, value=135.0, key="d_payment")
            d_cat = st.selectbox("Product Category", CATEGORIES, index=0, key="d_cat")
            d_seller = st.selectbox("Seller State", BRAZILIAN_STATES, index=24, key="d_seller")
            d_cust = st.selectbox("Customer State", BRAZILIAN_STATES, index=18, key="d_cust")
            
        submit_duration = st.form_submit_button("Estimate Duration ⏳", use_container_width=True)
        
    if submit_duration:
        payload = {
            "total_item_price": d_price, "total_freight_value": d_freight, "total_items": d_items,
            "total_payment_value": d_payment, "primary_product_category": d_cat,
            "primary_seller_state": d_seller, "customer_state": d_cust,
            "purchase_month": d_month, "purchase_weekday": d_weekday, "purchase_day": d_day
        }
        
        with st.spinner("Estimating..."):
            try:
                response = requests.post(f"{API_URL}/predict/delivery-duration", json=payload, timeout=10)
                if response.status_code == 200:
                    result = response.json()
                    st.divider()
                    st.metric(label="Estimated Delivery Time", value=f"{result['estimated_delivery_days']} Days")
                else:
                    st.error(f"API Error: {response.text}")
            except Exception as e:
                st.error(f"Connection Error: {e}")

# ==========================================
# PAGE 4: REVIEW INTELLIGENCE
# ==========================================
elif page == "📝 Review Intelligence":
    st.title("📝 Review Sentiment Analysis")
    st.markdown("Analyze customer reviews using Classical NLP (TF-IDF + Linear SVM).")
    
    with st.container():
        review_text = st.text_area(
            "Paste the customer review:", 
            "The product arrived before the deadline and is of excellent quality! I highly recommend it.",
            height=150
        )
        st.caption("Note: The API model is trained on Portuguese text. Preset examples will translate automatically.")
        
        if st.button("Analyze Sentiment 🧠", use_container_width=True):
            if not review_text.strip():
                st.warning("Please enter some text.")
            else:
                with st.spinner("Analyzing text..."):
                    try:
                        # For demo purposes, sending text directly. 
                        # If your API has the translator built-in, this will work.
                        response = requests.post(f"{API_URL}/analyze/review", json={"text": review_text}, timeout=10)
                        if response.status_code == 200:
                            result = response.json()
                            st.divider()
                            
                            # Display nicely based on sentiment
                            if result['sentiment'] == 'positive':
                                st.success(f"### Sentiment: POSITIVE 😊")
                            elif result['sentiment'] == 'negative':
                                st.error(f"### Sentiment: NEGATIVE 😠")
                            else:
                                st.warning(f"### Sentiment: NEUTRAL 😐")
                                
                            st.metric(label="Model Confidence", value=f"{result['confidence']:.2%}")
                            
                            st.subheader("Class Probabilities")
                            probs = result['class_probabilities']
                            df_probs = pd.DataFrame(list(probs.items()), columns=['Sentiment', 'Probability'])
                            st.bar_chart(df_probs.set_index('Sentiment'), height=300)
                            
                        else:
                            st.error(f"API Error: {response.text}")
                    except Exception as e:
                        st.error(f"Connection Error: {e}")

# ==========================================
# PAGE 5: CUSTOMER SEGMENTS
# ==========================================
elif page == "👥 Customer Segments":
    st.title("👥 Customer Segmentation")
    st.markdown("Predict the behavioral cluster of a customer based on RFM and behavioral metrics.")
    
    with st.form("segmentation_form"):
        col1, col2 = st.columns(2)
        with col1:
            recency = st.number_input("Recency (Days since last purchase)", min_value=0, value=30)
            frequency = st.number_input("Frequency (Number of orders)", min_value=1, value=1)
            monetary_total = st.number_input("Monetary Total (Total spend R$)", min_value=0.0, value=150.0)
            monetary_avg = st.number_input("Monetary Average (Avg order value R$)", min_value=0.0, value=150.0)
            
        with col2:
            avg_freight = st.number_input("Avg Freight Cost (R$)", min_value=0.0, value=15.0)
            avg_items = st.number_input("Avg Items per Order", min_value=1.0, value=1.0)
            avg_review = st.slider("Avg Review Score", 1.0, 5.0, 4.0)
            diversity = st.number_input("Category Diversity (Unique categories)", min_value=1, value=1)
            
        submit_segment = st.form_submit_button("Identify Segment 👤", use_container_width=True)
        
    if submit_segment:
        payload = {
            "recency_days": recency, "frequency": frequency, "monetary_total": monetary_total,
            "monetary_avg": monetary_avg, "avg_freight": avg_freight, "avg_items_per_order": avg_items,
            "avg_review_score": avg_review, "category_diversity": diversity
        }
        
        with st.spinner("Identifying segment..."):
            try:
                response = requests.post(f"{API_URL}/segment/customer", json=payload, timeout=10)
                if response.status_code == 200:
                    result = response.json()
                    st.divider()
                    st.success(f"**Segment Identified:** {result['segment_profile']}")
                    st.metric(label="Cluster ID", value=result['cluster_id'])
                else:
                    st.error(f"API Error: {response.text}")
            except Exception as e:
                st.error(f"Connection Error: {e}")




elif page == "📈 Sales Forecast":
    st.title("📈 Sales Trend & Forecast")
    st.markdown("Analyze historical sales trends and generate short-horizon revenue estimates.")
    st.markdown("<br>", unsafe_allow_html=True)
    
    st.subheader("Historical Weekly Revenue (Sample)")
    
    # For UI demonstration, generating mock historical data
    dates = pd.date_range(start="2018-01-01", periods=30, freq="W")
    historical_revenue = [150000 + (i * 2500) + (10000 if i % 4 == 0 else 0) for i in range(30)]
    hist_df = pd.DataFrame({"Revenue": historical_revenue}, index=dates)
    
    st.line_chart(hist_df, color="#00C9FF")
    
    st.divider()
    
    st.subheader("Short-Horizon Estimate")
    st.markdown("Select how many weeks ahead you want to forecast based on the trained time-series model.")
    
    with st.form("forecast_form"):
        horizon = st.slider("Forecast Horizon (Weeks)", min_value=1, max_value=12, value=4)
        submit_forecast = st.form_submit_button("Generate Forecast 🔮", use_container_width=True)
        
    if submit_forecast:
        with st.spinner("Calculating time-series forecast..."):
            try:
                response = requests.post(f"{API_URL}/forecast/sales", json={"horizon_weeks": horizon}, timeout=10)
                if response.status_code == 200:
                    result = response.json()
                    st.success("Forecast generated successfully!")
                    
                    # Display the forecast as a chart
                    forecast_dates = pd.date_range(start=dates[-1] + pd.Timedelta(weeks=1), periods=horizon, freq="W")
                    forecast_df = pd.DataFrame({"Estimated Revenue": result['forecast']}, index=forecast_dates)
                    
                    st.line_chart(forecast_df, color="#92FE9D")
                    
                    st.write("### Weekly Breakdown")
                    st.dataframe(forecast_df.style.format("R$ {:.2f}"), use_container_width=True)
                    
                    st.caption(f"ℹ️ {result['note']}")
                    
                else:
                    st.error(f"API Error: {response.text}")
            except Exception as e:
                st.error(f"Connection Error: {e}")