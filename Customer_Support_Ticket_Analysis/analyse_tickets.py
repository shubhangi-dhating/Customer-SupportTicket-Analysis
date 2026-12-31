import pandas as pd

def analyse_tickets():
    df = pd.read_csv("support_tickets.csv")

    print("\nFIRST 5 SUPPORT TICKETS")
    print(df.head())

    print("\nTOTAL TICKETS:", len(df))

    print("\nCATEGORY-WISE SUMMARY")
    print(df["Category"].value_counts())

    print("\nURGENCY-WISE SUMMARY")
    print(df["Urgency"].value_counts())

    print("\nCATEGORY AND URGENCY SUMMARY")
    summary = pd.crosstab(df["Category"], df["Urgency"])
    print(summary)
    summary.to_csv("ticket_summary.csv")
    print("\nAnalysis completed. Summary saved to ticket_summary.csv.")

if __name__ == "__main__":
    analyse_tickets()
