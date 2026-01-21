Online Movie Ticket Booking System (MySQL + Streamlit)

A full-stack database-driven movie ticket booking system built using MySQL for backend logic and Streamlit (Python) for the application interface.
The system supports seat-level booking, prevents double booking, and uses transaction-safe operations.

This project demonstrates real-world relational database design, data integrity, and backend logic, not just CRUD queries.


Features

View available movies, theaters, and shows

Check real-time seat availability for a selected show

Book one or multiple seats per booking

Prevents double booking using database constraints

Transaction-safe booking with rollback on failure

Clean separation of database logic and UI layer

Tech Stack

Database: MySQL

Backend Logic: SQL (constraints, joins, transactions)

Application Layer: Python

UI Framework: Streamlit

DB Connector: mysql-connector-python

Database Design Overview
Core Tables

users – stores user details

movies – stores movie information

theaters – stores theater details

shows – links movies with theaters and timings

seats – physical seats per theater

bookings – booking transactions

booking_seats – junction table for seat-level booking

Key Design Decisions

Composite Primary Key (show_id, seat_id) in booking_seats prevents double booking

Foreign keys enforce referential integrity

Seat identity handled via seat_id, not seat number, to avoid ambiguity across theaters

Implicit MySQL transactions ensure atomic booking operations


Double Booking Prevention (Core Logic)

Double booking is prevented at the database level, not just the UI:

PRIMARY KEY (show_id, seat_id)


This guarantees:

Same seat cannot be booked twice for the same show

Same seat can be booked for different shows

Database is the final authority (UI failures cannot corrupt data)


Booking Flow

User selects a show

System fetches available seats for that show

User selects seats and confirms booking

Booking and seat inserts occur in a single transaction

If any insert fails → rollback

On success → commit and UI refresh

Application Screens

Available Shows – lists all movies with theaters and show timings

Seat Availability – shows unbooked seats per show

Book Tickets – user selection, seat selection, booking confirmation

