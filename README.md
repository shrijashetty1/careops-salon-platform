CareOps – Unified Salon Operations Platform

CareOps is a unified operations platform designed to streamline salon business management by integrating lead tracking, booking automation, inventory management, and real-time analytics into a single dashboard.

This project was developed as part of a hackathon to demonstrate how service-based businesses can eliminate fragmented tools and manage operations through a centralized, data-driven system.

Features
Lead Management

Capture and track customer leads with service interests and status updates.

Booking Automation

Convert leads into bookings with automatic workflow updates.

Inventory Management

Inventory levels automatically update when services are booked.

Performance Dashboard

Real-time analytics including:

Total leads

Total bookings

Revenue

Conversion rate

Operational Health Score

A KPI scoring engine that evaluates overall business health based on:

Conversion efficiency

Revenue performance

Booking volume

Inventory stability

Tech Stack

Python

Streamlit

SQLite

Pandas

Plotly

System Architecture

The platform uses a relational database with the following core tables:

leads

bookings
inventory

Foreign key constraints ensure data integrity between leads and bookings.
Demo

The application demonstrates how a lead can be converted into a booking, which automatically updates revenue metrics and inventory levels while providing operational insights on the dashboard.

Author

Developed by Srijaa B Shetty
## Demo Video :https://www.loom.com/share/20d15feed867498f9c737707d2befd4f

How to Run the Project
1. Clone the repository
git clone https://github.com/shrijashetty1/careops-salon-platform.git
2. Navigate to the project folder
cd careops-salon-platform
3. Install required dependencies
pip install streamlit pandas plotly

(or if you have a requirements.txt)

pip install -r requirements.txt
4. Run the application
streamlit run app.py
5. Open in browser

The application will open automatically at:

http://localhost:8501
