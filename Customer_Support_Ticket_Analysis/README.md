# Customer Support Ticket Analysis

## Project Overview
A beginner-friendly AI/ML internship project demonstrating Python functions, CSV file handling, and Pandas analysis. It uses 50 fictional customer support tickets and summarises them by category and urgency.

## Technologies
- Python 3
- Pandas
- Python random module
- CSV

## Project Files
- `generate_tickets.py` — generates 50 fictional tickets.
- `analyse_tickets.py` — reads and analyses the tickets.
- `support_tickets.csv` — dataset containing 50 tickets.
- `ticket_summary.csv` — category and urgency summary.

## How to Run
1. Install Python 3.
2. Open this folder in VS Code and open its terminal.
3. Install Pandas:
   ```bash
   pip install pandas
   ```
4. Generate the dataset:
   ```bash
   python generate_tickets.py
   ```
5. Run the analysis:
   ```bash
   python analyse_tickets.py
   ```

If your system uses `python3`, replace `python` with `python3`.

## Analysis
The script displays the total number of tickets, counts by category, counts by urgency, and a combined category-versus-urgency table. It saves the combined summary in `ticket_summary.csv`.

All names and ticket details are fictional and intended for practice.
