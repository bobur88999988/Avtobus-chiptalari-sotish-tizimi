
class Bus:
    def __init__(self, bus_id, from_city, to_city, time, price, seats):
        self.bus_id = bus_id
        self.from_city = from_city
        self.to_city = to_city
        self.time = time
        self.price = price
        self.seats = seats

    def show_info(self):
        print(f"""
Avtobus ID: {self.bus_id}
Yo'nalish: {self.from_city} -> {self.to_city}
Vaqt: {self.time}
Narxi: {self.price} so'm
Bo'sh joylar: {self.seats}
""")


class Ticket:
    def __init__(self, ticket_id, passenger, bus_id, seat):
        self.ticket_id = ticket_id
        self.passenger = passenger
        self.bus_id = bus_id
        self.seat = seat

    def show_ticket(self):
        print(f"""
Chipta ID: {self.ticket_id}
Yo'lovchi: {self.passenger}
Avtobus ID: {self.bus_id}
O'rindiq: {self.seat}
""")


class TicketSystem:
    def __init__(self):
        self.buses = []
        self.tickets = []
        self.load_data()

    def load_data(self):
        try:
            with open("buses.txt", "r", encoding="utf-8") as file:
                for line in file:
                    data = line.strip().split("|")
                    if len(data) == 6:
                        self.buses.append(
                            Bus(data[0], data[1], data[2],
                                data[3], int(data[4]), int(data[5]))
                        )
        except FileNotFoundError:
            pass

        try:
            with open("tickets.txt", "r", encoding="utf-8") as file:
                for line in file:
                    data = line.strip().split("|")
                    if len(data) == 4:
                        self.tickets.append(
                            Ticket(data[0], data[1], data[2], data[3])
                        )
        except FileNotFoundError:
            pass

    def save_buses(self):
        with open("buses.txt", "w", encoding="utf-8") as file:
            for bus in self.buses:
                file.write(
                    f"{bus.bus_id}|{bus.from_city}|{bus.to_city}|"
                    f"{bus.time}|{bus.price}|{bus.seats}\n"
                )

    def save_tickets(self):
        with open("tickets.txt", "w", encoding="utf-8") as file:
            for ticket in self.tickets:
                file.write(
                    f"{ticket.ticket_id}|{ticket.passenger}|"
                    f"{ticket.bus_id}|{ticket.seat}\n"
                )

    def add_bus(self):
        bus_id = input("Avtobus ID: ")

        if any(bus.bus_id == bus_id for bus in self.buses):
            print("Bu ID mavjud!")
            return

        from_city = input("Qayerdan: ")
        to_city = input("Qayerga: ")
        time = input("Jo'nash vaqti: ")
        price = int(input("Chipta narxi: "))
        seats = int(input("O'rindiqlar soni: "))

        if price <= 0 or seats <= 0:
            print("Narx va o'rindiqlar soni musbat bo'lishi kerak!")
            return

        bus = Bus(bus_id, from_city, to_city, time, price, seats)
        self.buses.append(bus)
        self.save_buses()

        print("Avtobus muvaffaqiyatli qo'shildi!")

    def show_buses(self):
        if not self.buses:
            print("Avtobuslar mavjud emas!")
            return

        for bus in self.buses:
            bus.show_info()

    def buy_ticket(self):
        bus_id = input("Avtobus ID sini kiriting: ")

        bus = next(
            (b for b in self.buses if b.bus_id == bus_id), None
        )

        if bus is None:
            print("Avtobus topilmadi!")
            return

        if bus.seats <= 0:
            print("Bo'sh joy qolmagan!")
            return

        passenger = input("Yo'lovchi ismi: ")
        seat = input("O'rindiq raqami: ")

        if not seat.isdigit():
            print("O'rindiq raqami noto'g'ri!")
            return

        seat = int(seat)

        if seat < 1 or seat > bus.seats:
            print("O'rindiq raqami noto'g'ri!")
            return

        if any(
            t.bus_id == bus_id and t.seat == str(seat)
            for t in self.tickets
        ):
            print("Bu o'rindiq band!")
            return

        ticket_id = str(len(self.tickets) + 1)

        ticket = Ticket(ticket_id, passenger, bus_id, str(seat))
        self.tickets.append(ticket)

        bus.seats -= 1

        self.save_tickets()
        self.save_buses()

        print("Chipta muvaffaqiyatli sotib olindi!")
        print(f"To'lov: {bus.price} so'm")

    def show_tickets(self):
        if not self.tickets:
            print("Sotilgan chiptalar mavjud emas!")
            return

        for ticket in self.tickets:
            ticket.show_ticket()

    def search_ticket(self):
        ticket_id = input("Chipta ID sini kiriting: ")

        for ticket in self.tickets:
            if ticket.ticket_id == ticket_id:
                ticket.show_ticket()
                return

        print("Chipta topilmadi!")

    def cancel_ticket(self):
        ticket_id = input("Bekor qilinadigan chipta ID: ")

        for ticket in self.tickets:
            if ticket.ticket_id == ticket_id:
                bus = next(
                    (b for b in self.buses
                     if b.bus_id == ticket.bus_id), None
                )

                if bus:
                    bus.seats += 1
                    self.save_buses()

                self.tickets.remove(ticket)
                self.save_tickets()

                print("Chipta bekor qilindi!")
                return

        print("Chipta topilmadi!")

    def menu(self):
        while True:
            print("""
========== AVTOBUS CHIPTALARI TIZIMI ==========

1. Avtobuslar ro'yxati
2. Yangi avtobus qo'shish
3. Chipta sotib olish
4. Sotilgan chiptalar
5. Chipta qidirish
6. Chiptani bekor qilish
0. Chiqish

===============================================
""")

            choice = input("Tanlang: ")

            try:
                if choice == "1":
                    self.show_buses()

                elif choice == "2":
                    self.add_bus()

                elif choice == "3":
                    self.buy_ticket()

                elif choice == "4":
                    self.show_tickets()

                elif choice == "5":
                    self.search_ticket()

                elif choice == "6":
                    self.cancel_ticket()

                elif choice == "0":
                    print("Dastur tugadi!")
                    break

                else:
                    print("Noto'g'ri tanlov!")

            except ValueError:
                print("Xatolik: Son kiritishingiz kerak!")


# Dasturni ishga tushirish
system = TicketSystem()
system.menu()
