import streamlit as st
from db import get_connection

st.title("Online Movie Ticket Booking System")

conn = get_connection()
cursor = conn.cursor(dictionary=True)

# ---------------- USERS ----------------
cursor.execute("SELECT user_id, name FROM users")
users = cursor.fetchall()
user_map = {u["name"]: u["user_id"] for u in users}

# ---------------- SHOWS ----------------
cursor.execute("""
SELECT 
    s.show_id,
    m.title,
    t.theater_name,
    s.show_time
FROM shows s
JOIN movies m ON s.movie_id = m.movie_id
JOIN theaters t ON s.theater_id = t.theater_id
ORDER BY s.show_id
""")

shows = cursor.fetchall()

st.subheader("Available Shows")
st.table(shows)

# ---------------- SHOW SELECTION ----------------
st.subheader("Check Seat Availability")

show_ids = [row["show_id"] for row in shows]
selected_show = st.selectbox("Select Show ID", show_ids)

# ---------------- SEAT AVAILABILITY ----------------
available_seats = []

if st.button("Check Available Seats"):
    cursor.execute("""
        SELECT seat_id, seat_number
        FROM seats
        WHERE theater_id = (
            SELECT theater_id FROM shows WHERE show_id = %s
        )
        AND seat_id NOT IN (
            SELECT seat_id FROM booking_seats WHERE show_id = %s
        )
    """, (selected_show, selected_show))

    available_seats = cursor.fetchall()

    if available_seats:
        st.success("Available Seats")
        st.write([s["seat_number"] for s in available_seats])
    else:
        st.error("No seats available")

# ---------------- BOOKING SECTION ----------------
st.subheader("Book Tickets")

selected_user = st.selectbox("Select User", list(user_map.keys()))

# Always fetch fresh seats for booking (no stale state)
cursor.execute("""
    SELECT seat_id, seat_number
    FROM seats
    WHERE theater_id = (
        SELECT theater_id FROM shows WHERE show_id = %s
    )
    AND seat_id NOT IN (
        SELECT seat_id FROM booking_seats WHERE show_id = %s
    )
""", (selected_show, selected_show))

available_seats = cursor.fetchall()

# IMPORTANT FIX: use UNIQUE UI labels mapped to seat_id
seat_options = {
    f'{s["seat_number"]} (Seat ID {s["seat_id"]})': s["seat_id"]
    for s in available_seats
}

selected_seats = st.multiselect(
    "Select Seats",
    list(seat_options.keys())
)

# ---------------- CONFIRM BOOKING ----------------
if st.button("Confirm Booking"):
    if not selected_seats:
        st.error("Please select at least one seat")
    else:
        try:

            cursor.execute("""
                INSERT INTO bookings (user_id, show_id, booking_time)
                VALUES (%s, %s, NOW())
            """, (user_map[selected_user], selected_show))

            booking_id = cursor.lastrowid

            for seat_label in selected_seats:
                cursor.execute("""
                    INSERT INTO booking_seats (booking_id, seat_id, show_id)
                    VALUES (%s, %s, %s)
                """, (booking_id, seat_options[seat_label], selected_show))

            conn.commit()
            st.success("Booking successful!")
            st.rerun()


        except Exception as e:
            conn.rollback()
            st.error(f"Booking failed: {e}")
