from abc import ABC, abstractmethod

#PARENT CLASS

class Person(ABC):
    def __init__(self,person_id,name,age,contact_number):
        self.person_id = person_id
        self.name = name
        self.age = age
        self.__contact_number = contact_number
        
    def get_contact(self):
        return self.__contact_number
    
    def set_contact(self,contact_number):
        self.__contact_number = contact_number
        
    def display_details(self):
        print("ID: ",self.person_id)
        print("Name: ",self.name)
        print("Age: ",self.age)
        print("contact: ",self.__contact_number)
        
    @abstractmethod   
    def display_role(self):
        pass
    
    
#PASSENGER CLASS

class Passenger(Person):
    
    def __init__(self, person_id, name, age, contact_number,passport):
        super().__init__(person_id, name, age, contact_number)
        self.passport = passport
        
    def display_role(self):
        print("Role: Passenger")
        

#ADMIN CLASS

class Admin(Person):
    def __init__(self, person_id, name, age, contact_number):
        super().__init__(person_id, name, age, contact_number)
        
    def display_role(self):
        print("Role: Admin")
        
#STAFF CLASS

class Staff(Person):
    def __init__(self, person_id, name, age, contact_number,designation):
        super().__init__(person_id, name, age, contact_number)
        self.designation = designation
        
    def display_role(self):
        print("Role: Airline Staff")
        
        
#FLIGHT CLASS

class Flight:
    def __init__(self,flight_id,source,destination,date,price):
        self.flight_id = flight_id
        self.source = source
        self.destination = destination
        self.date = date
        self.price = price
        self.seats = ["E1","E2","E3","E4","E5"]
        self.booked_seats = []
        
    def display_flight(self):
        print("Flight ID: ",self.flight_id)
        print("Source: ",self.source)
        print("Destination: ",self.destination)
        print("Date: ",self.date)
        print("Price: ",self.price)
        
    def display_seats(self):
        print("Available Seats: ")
        for seat in self.seats:
            if seat not in self.booked_seats:
                print(seat,end=" ")
                
        print()
        
#ABSTRACT PAYMENT CLASS

class Payment(ABC):
    
    @abstractmethod
    def make_payment(self,amount):
        pass
    
#UPI PAYMENT

class UPI(Payment):
    def make_payment(self, amount):
        print("UPI Payment Successful")
        print("Amount: ",amount)
        return True
    
class Card(Payment):
    def make_payment(self, amount):
        print("Card Payment Successful")
        print("Amount: ",amount)
        return True
    
#CASH PAYMENT

class Cash(Payment):
    def make_payment(self, amount):
        print("Cash Payment Successful")
        print("Amount: ",amount)
        return True
    

#BOOKING CLASS

class Booking:
    booking_count = 100
    
    def __init__(self,passenger,flight,seat):
        Booking.booking_count += 1
        
        self.booking_id = Booking.booking_count
        self.passenger = passenger
        self.flight = flight
        self.seat = seat
        self.status = "Pending"
        
    def confirm_booking(self,payment):
        if self.seat in self.flight.booked_seats:
            print("Set Already Booked")
            return False
        
        self.flight.booked_seats.append(self.seat)
        
        if payment.make_payment(self.flight.price):
            self.status = "Confirmed"
            print("Booking Successful")
            return True
        
        self.flight.booked_seats.remove(self.seat)
        self.status = "Failed"
        return False
    
    def cancel_booking(self):
        if self.status == "Confirmed":
                
            self.status = "Cancelled"
            self.flight.booked_seats.remove(self.seat)
                
            refund = self.flight.price * 0.80
                
            print("Booked Cancelled")
            print("Refund Amount: ",refund)
                
        else:
            print("Booking Cannot Be Cancelled")
                
                
#TICKET CLASS

class Ticket:
    def __init__(self,booking):
        self.booking = booking
        
    def display_ticket(self):
        if self.booking.status == "Confirmed":
            print("\n===== AIRLINE TICKET=====")
            print("Booking ID: ",self.booking.booking_id)
            print("Passenger: ",self.booking.passenger.name)
            print("Flight: ",self.booking.flight.flight_id)
            print("Source: ",self.booking.flight.source)
            print("Destination: ",self.booking.flight.destination)
            print("Date: ",self.booking.flight.date)
            print("Seat: ",self.booking.seat)
            print("Amount: ",self.booking.flight.price)
            print("Status: ",self.booking.status)
            
        else:
            print("Ticket Not Available")
            
#AIRLINE SYSTEM CLASS

class AirlineSystem:
    def __init__(self):
        self.passengers = []
        self.flights = []
        self.bookings = []
        
        self.flights.append(
            Flight(101,"Kozhikode","Delhi","15-12-2026",4500)
        )
        
        self.flights.append(
            Flight(102,"Kochi","Mumbai","16-12-2026",3500)
        )
        
        self.flights.append(
            Flight(103,"Bangalore","Delhi","17-12-2026",5000)
            
        )
        
        
    #REGISTER PASSENGER
    
    def register_passenger(self):
        
        print("\n----- PASSENGER REGISTRATION -----")
        
        person_id = len(self.passengers) + 301
        
        name = input("Enter Name: ")
        age = int(input("Enter Age: "))
        contact = input("Enter Contact Number: ")
        passport = input("Enter Passport Number: ")
        
        passenger = Passenger(
            person_id,name,age,contact,passport
        )
        
        self.passengers.append(passenger)  
        
        print("Registration Successfull")
        print("Passenger ID: ",person_id)
        
    def view_passengers(self):
        print("\n----- REGISTERED PASSENGERS -----")

        for passenger in self.passengers:
            passenger.display_details()
            print("Passport:", passenger.passport)
            passenger.display_role()
        
    #VIEW FLIGHTS
    
    def view_flights(self):
        print("\n----- AVAILABLE FLIGHTS -----")
        
        for flight in self.flights:
            print()
            flight.display_flight()
            
    #SEARCH FLIGHTS
    
    def search_flights(self):
        source = input("Enter Source: ").lower()
        destination = input("Enter Destination: ").lower()
        
        found = False
        
        for flight in self.flights:
            if (flight.source.lower() == source and
                flight.destination.lower() == destination):
                flight.display_flight()
                found = True
                
        if not found:
            print("No Flights Found")
            
    # BOOK TICKET
    
    def book_ticket(self):
        if len(self.passengers) == 0:
            print("Please Register First!")
            return
        
        self.view_flights()
        
        try:
            person_id = int(input("\nEnter Passenger ID: "))
            flight_id = int(input("Enter Flight ID: "))
        except ValueError:
            print("Invalid ID!")
            return
        
        passenger = None
        flight = None
        
        for p in self.passengers:
            if p.person_id == person_id:
                passenger = p
                
        for f in self.flights:
            if f.flight_id == flight_id:
                flight = f
                
        if passenger is None or flight is None:
            print("Invalid Passenger or Flight!")
            return
        
        flight.display_seats()
        
        seat = input("Select Seat: ").upper()
        
        if seat not in flight.seats:
            print("Invalid Seat!")
            return
        
        if seat in flight.booked_seats:
            print("Seat Already Booked!")
            return
        
        print("\n1. UPI")
        print("2. Card")
        print("3. Cash")
        
        choice = input("Select Payment Method: ")
        
        if choice == "1":
            payment = UPI()
        elif choice == "2":
            payment = Card()
        elif choice == "3":
            payment = Cash()
        else:
            print("Invalid Payment Method")
            return
        
        booking = Booking(passenger,flight,seat)
        
        if booking.confirm_booking(payment):
            self.bookings.append(booking)
            ticket = Ticket(booking)
            ticket.display_ticket()
            
    # VIEW BOOKINGS
    
    def view_bookings(self):
        try:
            person_id = int(input("Enter Passenger ID: "))
        except ValueError:
            print("Invalid ID")
            return
        
        found = False
        
        for booking in self.bookings:
            if booking.passenger.person_id == person_id:
                print("\nBooking ID: ",booking.booking_id)
                print("Flight: ",booking.flight.flight_id)
                print("Seat: ",booking.seat)
                print("Status: ",booking.status)
                found = True
                
        if not found:
            print("No Bookings Found")
            
    #CANCEL BOOKING
    
    def cancel_booking(self):
        try:
            booking_id = int(input("Enter Booking ID: "))
        except ValueError:
            print("Invalid Booking ID")
            return
        
        for booking in self.bookings:
            if booking.booking_id == booking_id:
                booking.cancel_booking()
                return
            
        print("Booking Not Found")
        
    #MAIN MENU
    
    def main_menu(self):
        while True:
            print("\n===== AIRLINE RESERVATION SYSTEM =====")
            print("1. Register Passenger")
            print("2. View Passenger")
            print("3. Search Flights")
            print("4. Book Ticket")
            print("5. View Bookings")
            print("6. Cancel Booking")
            print("7. Exit")
            
            choice = input("Enter Your Choice: ")
        
            if choice == "1":
                self.register_passenger()
            elif choice == "2":
                self.view_passengers()
            elif choice == "3":
                self.search_flights()
            elif choice == "4":
                self.book_ticket()
            elif choice == "5":
                self.view_bookings()
            elif choice == "6":
                self.cancel_booking()
            elif choice == "7":
                print("Thank You!")
                break
            else:
                print("Invalid Choice!")          
        
        
#MAIN PROGRAM
airline = AirlineSystem()
airline.main_menu()
        
        
                
        
        
        