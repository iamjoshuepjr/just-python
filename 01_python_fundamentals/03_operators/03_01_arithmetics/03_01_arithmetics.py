"""
══════════════════════════════════════════════════════════════════════════════════════════════════
                                FUNDAMENTALS - PYTHON DATA TYPES
══════════════════════════════════════════════════════════════════════════════════════════════════
                            D O C U M E N T A T I O N   C R E D I T S
══════════════════════════════════════════════════════════════════════════════════════════════════
 Document Author:   @iamjoshuepjr
 GitHub Profile:    https://github.com/iamjoshuepjr
 Creation Date:     December 02, 2026
 Modification Date: December 10, 2026
 Project:           Python Fundamentals - 03 Operators
 Project Status:    Active Learning - Arithmetics Operators 
 Code Version:      1.0.1
"""

# =================================================
#          SESION 2 - ARITHMETICS OPERATORS
# =================================================

# addition variables
initial_balance: float = 1489532
deposit_amount: float = 52895720
available_balance: float = initial_balance + deposit_amount

# subtraction variables
atm_withdrawal: float = 5269847
remaining_balance: float = available_balance - atm_withdrawal

# multiplication variables
transfer_amount: float = 15563894
gmf_rate: float = 0.0004
gmf_charge: float = transfer_amount * gmf_rate
post_gmf_balance: float = remaining_balance - gmf_charge

# division variables
total_loan: float = 2983676
installments_count: int = 12
monthly_installment: float = total_loan / installments_count
post_loan_balance: float = post_gmf_balance + total_loan

# floor division variables
bill_denomination: float = 100.0
bills_dispensed_count: int = int(post_loan_balance // bill_denomination)

# modulus variables
remaining_cents_or_change: float = post_loan_balance % bill_denomination

# exponentiation variables
monthly_growth_factor: float = 1.015
compounding_months: int = 12
accumulated_growth_factor: float = monthly_growth_factor ** compounding_months

print()
print("          =====================================================")
print("                           AEGIS SOVEREIGN BANK             ")
print("          =====================================================")
print("                          Addition Operations (+) ")
print("          =====================================================")
print(f"          Initial Balance: $ {initial_balance:,.2f} USD")
print(f"          Deposit Amount: $ {deposit_amount:,.2f} USD")
print("          =====================================================")
print(f"          Available Balance: $ {available_balance:,.2f} USD")
print("          =====================================================\n")
print("                        Subtraction Operations (-) ")
print("          =====================================================")
print(f"          Available Balance: $ {available_balance:,.2f} USD")
print(f"          ATM Withdrawal: $ {atm_withdrawal:,.2f} USD")
print("          =====================================================")
print(f"          Remaining Balance: $ {remaining_balance:,.2f} USD")
print("          =====================================================\n")
print("                        Multiplication Operations (*) ")
print("          =====================================================")
print(f"          Current Balance Before GMF: $ {remaining_balance:,.2f} USD") 
print(f"          GMF Rate: {gmf_rate}")
print(f"          Transfer Amount: $ {transfer_amount:,.2f} USD")
print("          =====================================================")
print(f"          GMF Charge: $ {gmf_charge:,.2f} USD")
print(f"          Balance After GMF: $ {post_gmf_balance:,.2f} USD")
print("          =====================================================\n")
print("                        Division Operations (/) ")
print("          =====================================================")
print(f"          Balance After GMF: $ {post_gmf_balance:,.2f} USD")
print(f"          Total Loan: $ {total_loan:,.2f} USD")
print(f"          Installment Count: {installments_count} Months")
print(f"          Monthly Installment: $ {monthly_installment:,.2f} USD")
print("          =====================================================")
print(f"          Balance After Loan Disbursement: $ {post_loan_balance:,.2f} USD")
print("          =====================================================\n")
print("                       Floor Division Operations (//) ")
print("          =====================================================")
print(f"          Balance Evaluated: $ {post_loan_balance:,.2f} USD")
print(f"          Bill Denomination: $ {bill_denomination:,.2f} USD")
print("          =====================================================")
print(f"          Whole Bills Count: {bills_dispensed_count:,} (USD 100)")
print("          =====================================================\n")
print("                         Modulus Operations (%) ")
print("          =====================================================")
print(f"          Balance Evaluated: $ {post_loan_balance:,.2f} USD")
print(f"          Bill Denomination: ${bill_denomination:,.2f} USD")
print("          =====================================================")
print(f"          Remainder After Whole Bills: $ {remaining_cents_or_change:,.2f} USD")
print("          =====================================================\n")
print("                       Exponentiation Operations (**) ")
print("          =====================================================")
print(f"          Monthly Growth Factor: {monthly_growth_factor}")
print(f"          Compounding Months: {compounding_months}")
print("          =====================================================")
print(f"          Accumulated Growth Factor: {accumulated_growth_factor:,.4f}")
print("          =====================================================")