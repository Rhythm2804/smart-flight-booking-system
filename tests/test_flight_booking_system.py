import unittest

from flight_booking_system.booking import BookingSystem


class TestBookingSystem(unittest.TestCase):
    def setUp(self) -> None:
        self.system = BookingSystem()
        self.system.add_flight("F001", "NYC", "LAX", 2)

    def test_add_flight(self):
        self.system.add_flight("F002", "SFO", "SEA", 3)
        self.assertEqual(len(self.system.get_available_flights()), 2)

    def test_book_seat(self):
        booking = self.system.book_seat("Alice", "F001")
        self.assertEqual(booking.seat_number, 1)
        self.assertEqual(len(self.system.get_bookings("F001")), 1)

    def test_book_until_full(self):
        self.system.book_seat("Alice", "F001")
        self.system.book_seat("Bob", "F001")
        with self.assertRaises(ValueError):
            self.system.book_seat("Charlie", "F001")

    def test_cancel_booking(self):
        self.system.book_seat("Alice", "F001")
        self.system.cancel_booking("Alice", "F001")
        self.assertEqual(self.system.get_available_flights()[0].available_seats, 2)

    def test_get_bookings_for_nonexistent_flight(self):
        with self.assertRaises(ValueError):
            self.system.get_bookings("F999")


if __name__ == "__main__":
    unittest.main()
