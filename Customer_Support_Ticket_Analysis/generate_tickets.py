import pandas as pd
import random

names = ["Rahul", "Priya", "Amit", "Sneha", "Rohan",
         "Neha", "Karan", "Pooja", "Arjun", "Anjali"]
categories = ["Login", "Payment", "Delivery", "Refund", "Technical"]
urgencies = ["High", "Medium", "Low"]
issues = {
    "Login": "Unable to log in to account",
    "Payment": "Payment transaction failed",
    "Delivery": "Order delivery is delayed",
    "Refund": "Refund has not been received",
    "Technical": "Application keeps crashing"
}

def generate_tickets(number_of_tickets=50):
    tickets = []
    for i in range(1, number_of_tickets + 1):
        category = random.choice(categories)
        tickets.append({
            "Ticket_ID": f"T{i:03d}",
            "Customer_Name": random.choice(names),
            "Category": category,
            "Urgency": random.choice(urgencies),
            "Issue": issues[category]
        })
    df = pd.DataFrame(tickets)
    df.to_csv("support_tickets.csv", index=False)
    print(f"{number_of_tickets} support tickets created successfully.")

if __name__ == "__main__":
    generate_tickets(50)
