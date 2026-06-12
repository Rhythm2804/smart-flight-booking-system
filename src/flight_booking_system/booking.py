"""Intelligent flight booking system algorithms."""

from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass, field
from typing import Dict, List, Optional


@dataclass(frozen=True)
class Flight:
    flight_id: str
    origin: str
    destination: str
    capacity: int
    available_seats: int


@dataclass
class Booking:
    passenger_name: str
    flight_id: str
    seat_number: int


class BookingSystem:
    """Simple flight booking system with capacity planning and seat assignment."""

    def __init__(self) -> None:
        self.flights: Dict[str, Flight] = {}
        self.bookings: Dict[str, List[Booking]] = defaultdict(list)

    def add_flight(self, flight_id: str, origin: str, destination: str, capacity: int) -> None:
        if capacity <= 0:
            raise ValueError("Flight capacity must be positive")
        if flight_id in self.flights:
            raise ValueError(f"Flight {flight_id} already exists")
        self.flights[flight_id] = Flight(flight_id, origin, destination, capacity, capacity)

    def book_seat(self, passenger_name: str, flight_id: str) -> Booking:
        flight = self._get_flight(flight_id)
        if flight.available_seats <= 0:
            raise ValueError("No seats available")
        seat_number = flight.capacity - flight.available_seats + 1
        self._update_flight_seats(flight_id, flight.available_seats - 1)
        booking = Booking(passenger_name, flight_id, seat_number)
        self.bookings[flight_id].append(booking)
        return booking

    def cancel_booking(self, passenger_name: str, flight_id: str) -> None:
        flight = self._get_flight(flight_id)
        current_bookings = self.bookings.get(flight_id, [])
        for index, booking in enumerate(current_bookings):
            if booking.passenger_name == passenger_name:
                del current_bookings[index]
                self._update_flight_seats(flight_id, flight.available_seats + 1)
                return
        raise ValueError("Booking not found")

    def get_available_flights(self) -> List[Flight]:
        return [flight for flight in self.flights.values() if flight.available_seats > 0]

    def get_bookings(self, flight_id: str) -> List[Booking]:
        self._ensure_flight_exists(flight_id)
        return list(self.bookings.get(flight_id, []))

    def _get_flight(self, flight_id: str) -> Flight:
        self._ensure_flight_exists(flight_id)
        return self.flights[flight_id]

    def _ensure_flight_exists(self, flight_id: str) -> None:
        if flight_id not in self.flights:
            raise ValueError(f"Flight {flight_id} does not exist")

    def _update_flight_seats(self, flight_id: str, available_seats: int) -> None:
        flight = self.flights[flight_id]
        self.flights[flight_id] = Flight(
            flight.flight_id,
            flight.origin,
            flight.destination,
            flight.capacity,
            available_seats,
        )
