# from threading import Thread,Condition
# import  time
# import random
#
# from BankAccount import Account
#
#
# class TicketSeller:
#     def __init__(self):
#         self.tickets = 0
#         self.cond = Condition()
#     def get_tickets(self,ticket):
#         with self.cond:
#             self.tickets += ticket
#             print(f'加入了{ticket}张票还剩{self.tickets}张票')
#             self.cond.notify()
#
#
#
#     def sell_tickets(self,ticket):
#         with self.cond:
#             while self.tickets < ticket:
#                 print(f'票已经卖空,请等待加入票')
#                 self.cond.wait()
#             self.tickets -= ticket
#             print(f'卖出{ticket}张票，剩余{self.tickets}张票')
#             self.cond.notify()
#
#
#
#
# class PrintTicket(Thread):
#     def __init__(self, ticket : TicketSeller):
#         super().__init__()
#         self.ticket = ticket
#     def run(self):
#         while True:
#             random.randint(1,100)
#             self.ticket.get_tickets(ticket=self.ticket)
#             time.sleep(3)
#
# class PrintTickets(Thread):
#     def __init__(self, ticket : TicketSeller):
#         super().__init__()
#         self.ticket = ticket
#     def run(self):
#         while True:
#             random.randint(1, 100)
#             self.ticket.sell_tickets(ticket=self.ticket)
#
#             time.sleep(3)
#
#
#
# if __name__ == '__main__':
#     s = TicketSeller()
#     a = PrintTicket(s)
#     c = PrintTickets(s)
#     a.start()
#     c.start()
#     a.join()
#     c.join()


import threading
import time

class TicketSeller:
    def __init__(self, tickets):
        self.tickets = tickets
        self.lock = threading.Lock()

    def sell_ticket(self, name):
        while True:
            with self.lock:
                if self.tickets > 0:
                    print(f"{name} 卖出一张票，剩余 {self.tickets-1} 张")
                    self.tickets -= 1
                    time.sleep(0.2)
                else:
                    break

if __name__ == "__main__":
    seller = TicketSeller(10)
    threads = [threading.Thread(target=seller.sell_ticket, args=(f"窗口{i}",)) for i in range(3)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()

