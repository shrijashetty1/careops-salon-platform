import streamlit as st

from database import create_tables
create_tables()

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="CareOps | Salon Management",
    page_icon="💼",
    layout="wide"
)

# ---------------- PROFESSIONAL SaaS STYLING ----------------
st.markdown("""
<style>

    /* Page background */
    .stApp {
        background-color: #0f172a;
    }

    /* Metric Cards */
    .stMetric {
        background-color: #1e293b;
        padding: 20px;
        border-radius: 12px;
        border: 1px solid #334155;
        transition: 0.2s ease-in-out;
    }

    .stMetric:hover {
        border: 1px solid #6366f1;
        transform: translateY(-3px);
    }

    /* Buttons */
    .stButton>button {
        background-color: #6366f1;
        color: white;
        border-radius: 8px;
        height: 42px;
        font-weight: 500;
        border: none;
    }

    .stButton>button:hover {
        background-color: #4f46e5;
    }

</style>
""", unsafe_allow_html=True)

# ---------------- PROFESSIONAL HEADER ----------------
st.markdown("# CareOps")

st.markdown("### Unified Operations Platform for Modern Salons")

st.caption("Centralized management for leads, bookings, inventory, and performance analytics.")

st.divider()


st.sidebar.title("Navigation")

menu = st.sidebar.radio(
    "Go to",
    ["Dashboard", "Leads", "Bookings", "Inventory"]
)

if menu == "Dashboard":
    st.header("📊 Salon Performance Dashboard")

    from database import get_connection
    import pandas as pd
    import plotly.express as px

    conn = get_connection()

    leads = pd.read_sql("SELECT * FROM leads", conn)
    bookings = pd.read_sql("SELECT * FROM bookings", conn)
    inventory_df = pd.read_sql("SELECT * FROM inventory", conn)


    conn.close()

    total_leads = len(leads)
    total_bookings = len(bookings)

    total_revenue = bookings["price"].sum() if not bookings.empty else 0

    conversion_rate = (
        (total_bookings / total_leads) * 100
        if total_leads > 0 else 0
    )

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Leads", total_leads)
    col2.metric("Total Bookings", total_bookings)
    col3.metric("Total Revenue", f"₹ {total_revenue}")
    col4.metric("Conversion Rate", f"{conversion_rate:.1f}%")

    if not bookings.empty:
        st.subheader("Revenue by Service")
        st.divider()

        revenue_chart = px.bar(
            bookings,
            x="service",
            y="price",
            title="Revenue Distribution",
        )

        st.plotly_chart(revenue_chart)
    if not bookings.empty:

        st.subheader("🧠 Business Insights")

        # Most Popular Service
        popular_service = bookings["service"].value_counts().idxmax()
        st.write(f"🔥 Most Popular Service: **{popular_service}**")

        # Most Profitable Service
        revenue_by_service = bookings.groupby("service")["price"].sum()
        top_revenue_service = revenue_by_service.idxmax()
        st.write(f"💰 Most Profitable Service: **{top_revenue_service}**")

        # Best Performing Staff
        revenue_by_staff = bookings.groupby("staff")["price"].sum()
        top_staff = revenue_by_staff.idxmax()
        st.write(f"👩‍💼 Best Performing Staff: **{top_staff}**")

        # Average Revenue Per Booking
        avg_revenue = bookings["price"].mean()
        st.write(f"📈 Average Revenue per Booking: ₹ {avg_revenue:.2f}")
        st.divider()
        st.subheader("📊 Operational Health Score")

        score = 0

        # Conversion score
        if conversion_rate >= 60:
            score += 30
        elif conversion_rate >= 30:
            score += 20
        else:
            score += 10

        # Revenue score
        if total_revenue >= 5000:
            score += 30
        elif total_revenue >= 2000:
            score += 20
        else:
            score += 10

        # Inventory health score
        low_stock_count = len(inventory_df[inventory_df["quantity"] < 5])

        if low_stock_count == 0:
            score += 20
        elif low_stock_count <= 2:
            score += 10

        # Booking volume score
        if total_bookings >= 10:
            score += 20
        elif total_bookings >= 5:
            score += 10

        st.metric("Business Health Score", f"{score} / 100")

    

if menu == "Leads":
    st.header("📋 Leads Management")

    # Add New Lead Form
    st.subheader("Add New Lead")

    name = st.text_input("Customer Name")
    phone = st.text_input("Phone Number")
    service = st.selectbox(
        "Service Interested",
        ["Haircut", "Facial", "Hair Color"]
    )

    if st.button("Add Lead"):
        from database import get_connection
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO leads (name, phone, service_interest, status)
            VALUES (?, ?, ?, ?)
        """, (name, phone, service, "New"))

        conn.commit()
        conn.close()

        st.success("Lead Added Successfully!")

    # Display All Leads
    st.subheader("All Leads")

    from database import get_connection
    import pandas as pd

    conn = get_connection()
    leads_df = pd.read_sql("SELECT * FROM leads", conn)
    conn.close()

    st.dataframe(leads_df)

if menu == "Bookings":
    st.header("📅 Bookings Management")

    from database import get_connection
    import pandas as pd

    conn = get_connection()

    leads_df = pd.read_sql(
        "SELECT * FROM leads WHERE status != 'Converted'",
        conn
    )

    if not leads_df.empty:

        st.subheader("Create Booking")

        lead_id = st.selectbox(
            "Select Lead ID",
            leads_df["id"]
        )

        service = st.selectbox(
            "Service",
            ["Haircut", "Facial", "Hair Color"]
        )

        if service == "Haircut":
            default_price = 500
        elif service == "Facial":
            default_price = 1000
        else:
            default_price = 1500

        date = st.date_input("Appointment Date")

        staff = st.selectbox(
            "Assign Staff",
            ["Anita", "Riya", "Kavya"]
        )

        price = st.number_input(
            "Service Price",
            min_value=0.0,
            value=float(default_price)
        )

        if st.button("Create Booking"):

            cursor = conn.cursor()

            cursor.execute("""
                INSERT INTO bookings (lead_id, service, date, staff, price, status)
                VALUES (?, ?, ?, ?, ?, ?)
            """, (lead_id, service, str(date), staff, price, "Scheduled"))

            cursor.execute("""
                UPDATE leads
                SET status = 'Converted'
                WHERE id = ?
            """, (lead_id,))

            if service == "Haircut":
                cursor.execute("""
                    UPDATE inventory
                    SET quantity = quantity - 1
                    WHERE item_name = 'Shampoo'
                """)
            elif service == "Facial":
                cursor.execute("""
                    UPDATE inventory
                    SET quantity = quantity - 1
                    WHERE item_name = 'Facial Kit'
                """)
            else:
                cursor.execute("""
                    UPDATE inventory
                    SET quantity = quantity - 1
                    WHERE item_name = 'Hair Dye'
                """)

            conn.commit()
            st.success("Booking Created, Lead Converted & Inventory Updated!")

    else:
        st.warning("No available leads to convert.")

    st.subheader("All Bookings")
    bookings_df = pd.read_sql("SELECT * FROM bookings", conn)
    st.dataframe(bookings_df)

    conn.close()



    

if menu == "Inventory":
    st.header("📦 Inventory Management")

    from database import get_connection
    import pandas as pd

    conn = get_connection()
    cursor = conn.cursor()

    # Add new inventory item
    st.subheader("Add New Item")

    item_name = st.text_input("Item Name")
    quantity = st.number_input("Quantity", min_value=0)

    if st.button("Add Item"):
        cursor.execute("""
            INSERT INTO inventory (item_name, quantity)
            VALUES (?, ?)
        """, (item_name, quantity))
        conn.commit()
        st.success("Item Added Successfully!")

    # Show inventory table
    st.subheader("Current Inventory")

    inventory_df = pd.read_sql("SELECT * FROM inventory", conn)
    st.dataframe(inventory_df)
    low_stock = inventory_df[inventory_df["quantity"] < 5]

    if not low_stock.empty:
        st.error("⚠ Critical Low Stock Items")
        st.dataframe(low_stock)

    


    conn.close()
