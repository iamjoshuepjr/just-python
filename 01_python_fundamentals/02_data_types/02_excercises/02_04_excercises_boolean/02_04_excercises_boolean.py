"""
══════════════════════════════════════════════════════════════════════════════════════════════════
                                FUNDAMENTALS - PYTHON DATA TYPES
══════════════════════════════════════════════════════════════════════════════════════════════════
                            D O C U M E N T A T I O N   C R E D I T S
══════════════════════════════════════════════════════════════════════════════════════════════════
 Document Author:  @iamjoshuepjr
 GitHub Profile:   https://github.com/iamjoshuepjr
 Creation Date:    December 01, 2026
 Project:          Python Fundamentals - Data Types
 Project Status:   Active Learning - Data Types 
 Code Version:     1.0.0
"""

# =========================================
#          SESION 1 - DATA TYPES
# =========================================

# var_name: type      -> indicates reference to the data type we are using (type hint)
# the type() function -> allows us to know the data type of the variable
# the id() function   -> allows us to know the memory address in which the value is stored

# 1. Boolean (bool)

is_wire_authorized: bool = True
is_aml_flagged: bool = False
has_biometric_enrolled: bool = True
is_account_frozen: bool = False
requieres_dual_approval: bool = True
is_swift_enabled: bool = True
is_kyc_verified: bool = True

print()
print("          =============================================")
print("                      AEGIS SOVEREIGN BANK             ")
print("          =============================================")
print(f"          Wire Authorized:    {is_wire_authorized}")
print(f"          AML Flagged:        {is_aml_flagged}")
print(f"          Biometric Enrolled: {has_biometric_enrolled}")
print(f"          Dual Approval:      {requieres_dual_approval}")
print(f"          SWIFT Enabled:      {is_swift_enabled}")
print(f"          KYC Verified:       {is_kyc_verified}")
print("          =============================================")
print("                           METADATA")
print("          =============================================")
print("           1. is_wire_authorized")
print(f"             Datatype    -> {type(is_wire_authorized).__name__}")
print(f"             Memory ID   -> {id(is_wire_authorized)}")
print(f"             Is Boolean  -> {isinstance(is_wire_authorized, bool)}\n")
print("           2. is_aml_flagged")
print(f"             Datatype    -> {type(is_aml_flagged).__name__}")
print(f"             Memory ID   -> {id(is_aml_flagged)}")
print(f"             Is Boolean  -> {isinstance(is_aml_flagged, bool)}\n")
print("           3. has_biometric_enrolled")
print(f"             Datatype    -> {type(has_biometric_enrolled).__name__}")
print(f"             Memory ID   -> {id(has_biometric_enrolled)}")
print(f"             Is Boolean  -> {isinstance(has_biometric_enrolled, bool)}\n")
print("           4. is_account_frozen")
print(f"             Datatype    -> {type(is_account_frozen).__name__}")
print(f"             Memory ID   -> {id(is_account_frozen)}")
print(f"             Is Boolean  -> {isinstance(is_account_frozen, bool)}\n")
print("           5. requieres_dual_approval")
print(f"             Datatype    -> {type(requieres_dual_approval).__name__}")
print(f"             Memory ID   -> {id(requieres_dual_approval)}")
print(f"             Is Boolean  -> {isinstance(requieres_dual_approval, bool)}\n")
print("           6. is_swift_enabled")
print(f"             Datatype    -> {type(is_swift_enabled).__name__}")
print(f"             Memory ID   -> {id(is_swift_enabled)}")
print(f"             Is Boolean  -> {isinstance(is_swift_enabled, bool)}\n")
print("           7. is_kyc_verified")
print(f"             Datatype    -> {type(is_kyc_verified).__name__}")
print(f"             Memory ID   -> {id(is_kyc_verified)}")
print(f"             Is Boolean  -> {isinstance(is_kyc_verified, bool)}\n")