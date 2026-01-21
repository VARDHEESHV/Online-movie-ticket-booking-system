USE movie_ticket_booking;

INSERT INTO users (name, email, phone) VALUES
('Ram', 'ram@gmail.com', '9876543210'),
('Sita', 'sita@gmail.com', '9123456789'),
('Arjun', 'arjun@gmail.com', '9988776655'),
('Priya', 'priya@gmail.com', '9090909090'),
('Karthik', 'karthik@gmail.com', '9345678123');

INSERT INTO movies (title, language, duration_minutes) VALUES
('Inception', 'English', 148),
('Interstellar', 'English', 169),
('Baahubali', 'Telugu', 159),
('Vikram', 'Tamil', 174),
('KGF', 'Kannada', 156);

INSERT INTO theaters (theater_name, city) VALUES
('PVR Cinemas', 'Chennai'),
('INOX', 'Bangalore'),
('AGS Cinemas', 'Chennai');

INSERT INTO shows (movie_id, theater_id, show_time) VALUES
(1, 1, '2026-01-20 10:00:00'),
(1, 1, '2026-01-20 14:00:00'),
(2, 2, '2026-01-20 18:30:00'),
(3, 3, '2026-01-21 11:00:00'),
(4, 1, '2026-01-21 21:00:00');

INSERT INTO seats (theater_id, seat_number) VALUES
(1, 'A1'), (1, 'A2'), (1, 'A3'), (1, 'A4'), (1, 'A5'),
(2, 'A1'), (2, 'A2'), (2, 'A3'), (2, 'A4'), (2, 'A5'),
(3, 'A1'), (3, 'A2'), (3, 'A3'), (3, 'A4'), (3, 'A5');

INSERT INTO bookings (user_id, show_id, booking_time)
VALUES (1, 1, NOW());

INSERT INTO booking_seats (booking_id, seat_id, show_id) VALUES
(1, 1, 1),
(1, 2, 1);
