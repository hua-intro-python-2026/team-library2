#total_late_fees(loans, allowed_days): 
# 0.20 € τη μέρα καθυστέρησης, έως 5.00 € ανά δανεισμό
# στρογγυλεμένο σε 2 δεκαδικά""

def total_late_fees(loans, allowed_days):
    total = 0
    for loan in loans:
        late_days = max(0, loan["days_kept"] - allowed_days)
        fee = min(late_days * 0.20, 5.00)
        total += fee
    return round(total, 2)