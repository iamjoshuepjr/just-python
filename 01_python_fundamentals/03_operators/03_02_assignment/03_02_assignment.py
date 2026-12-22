"""
══════════════════════════════════════════════════════════════════════════════════════════════════
                                FUNDAMENTALS - PYTHON DATA TYPES
══════════════════════════════════════════════════════════════════════════════════════════════════
                            D O C U M E N T A T I O N   C R E D I T S
══════════════════════════════════════════════════════════════════════════════════════════════════
 Document Author:   @iamjoshuepjr
 GitHub Profile:    https://github.com/iamjoshuepjr
 Creation Date:     December 12, 2026
 Project:           Python Fundamentals - 03 Operators
 Project Status:    Active Learning - Arithmetics Operators 
 Code Version:      1.0.0
"""

# =================================================
#          SESION 2 - ASSIGNMENT OPERATORS
# =================================================

# simple assignment (=)
account_balance: float = 194989532.0
initial_balance_snapshot: float = account_balance

# addition assignment (+=)
# account_balance = account_balance + deposit_amount
deposit_amount: float = 52895720.0
account_balance += deposit_amount
balance_after_deposit: float = account_balance

# subtraction assignment (-=)
# account_balance -= atm_withdrawal
atm_withdrawal: float = 5269847.0
account_balance -= atm_withdrawal
balance_after_withdrawal: float = account_balance

# multiplication assignment (*=)
# account_balance = account_balance * yield_factor
yield_factor: float = 1.015
account_balance *= yield_factor
balance_after_yield: float = account_balance

# division assignment (/=)
# tranche_amount =  trache_amount / tranches_count
tranches_count: float = 4.0
tranche_amount: float = account_balance
tranche_amount /= tranches_count

# floor division assignment (//=)
# whole_bills_count = whole_bills_count // bill_denomination
bill_denomination: float = 100.0
whole_bills_count: float = account_balance
whole_bills_count //= bill_denomination

# modulus assignment (%=)
# remainder_usd = remainder_usd % bill_denomination
remainder_usd: float = account_balance
remainder_usd %= bill_denomination

# exponentiation assignment (**=)
# compouding_factor = compounding_factor ** compounding_months
compounding_months: int = 12
compounding_factor: float = yield_factor
compounding_factor **= compounding_months

print()
print("          =====================================================")
print("                           AEGIS SOVEREIGN BANK             ")
print("          =====================================================")
print("                           Simple Assignment (=)                ")
print("          =====================================================")
print(f"          Initial Balance:          $ {initial_balance_snapshot:,.2f} USD")
print("          =====================================================\n")
print("                      Addition Assignment (+=)               ")
print("          =====================================================")
print(f"          Deposit Added:            $ {deposit_amount:,.2f} USD")
print(f"          Balance After Deposit:    $ {balance_after_deposit:,.2f} USD")
print("          =====================================================\n")
print("                    Subtraction Assignment (-=)              ")
print("          =====================================================")
print(f"          ATM Withdrawal:           $ {atm_withdrawal:,.2f} USD")
print(f"          Balance After Withdrawal: $ {balance_after_withdrawal:,.2f} USD")
print("          =====================================================\n")
print("                   Multiplication Assignment (*=)            ")
print("          =====================================================")
print(f"          Yield Factor:             {yield_factor}")
print(f"          Balance After Yield:      $ {balance_after_yield:,.2f} USD")
print("          =====================================================\n")
print("                     Division Assignment (/=)                ")
print("          =====================================================")
print(f"          Balance Evaluated:        $ {account_balance:,.2f} USD")
print(f"          Tranches Count:           {int(tranches_count)} Tranches")
print(f"          Tranche Amount:           $ {tranche_amount:,.2f} USD")
print("          =====================================================\n")
print("                  Floor Division Assignment (//=)            ")
print("          =====================================================")
print(f"          Balance Evaluated:        $ {account_balance:,.2f} USD")
print(f"          Bill Denomination:        $ {bill_denomination:,.2f} USD")
print(f"          Whole Bills Count:        {int(whole_bills_count):,} (USD 100)")
print("          =====================================================\n")
print("                       Modulus Assignment (%=)               ")
print("          =====================================================")
print(f"          Balance Evaluated:        $ {account_balance:,.2f} USD")
print(f"          Bill Denomination:        $ {bill_denomination:,.2f} USD")
print(f"          Remainder After Bills:    $ {remainder_usd:,.2f} USD")
print("          =====================================================\n")
print("                   Exponentiation Assignment (**=)           ")
print("          =====================================================")
print(f"          Yield Factor Base:        {yield_factor}")
print(f"          Compounding Months:       {compounding_months} Months")
print(f"          Accumulated Factor:       {compounding_factor:,.4f}")
print("          =====================================================")