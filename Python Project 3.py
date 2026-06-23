# ============================================================
#  PROJECT 3 — ENTERPRISE RANDOM PASSWORD GENERATOR
#  DecodeLabs Industrial Training Kit | Batch 2026
#  Author : Sneha Haseja
#   Concepts: Library Integration + String Manipulation
#             Gatekeeper Pattern + Accumulator Pattern
#             IPO Model + Defensive Coding
# ============================================================

import string   
import secrets  
import math     


NIST_MINIMUM_LENGTH  = 15
NIST_MAXIMUM_LENGTH  = 64  


ENTROPY_WEAK    = 40   
ENTROPY_FAIR    = 60   
ENTROPY_STRONG  = 80   


def get_password_length() -> int:
  
    while True:  
        raw = input(
            f"\n  Enter desired password length "
            f"({NIST_MINIMUM_LENGTH}–{NIST_MAXIMUM_LENGTH}): "
        ).strip()

        
        if not raw.isdigit():
            print("  [ERROR] Please enter a whole number only.")
            continue 

        length = int(raw)

       
        if length < NIST_MINIMUM_LENGTH:
            print(
                f"  [ERROR] NIST 2024 requires a minimum of "
                f"{NIST_MINIMUM_LENGTH} characters for security."
            )
            continue

        
        if length > NIST_MAXIMUM_LENGTH:
            print(
                f"  [ERROR] NIST 2024 requires a maximum of "
                f"{NIST_MAXIMUM_LENGTH} characters for security."
            )
            continue

        return length 


def get_character_pool() -> str:
  
    print("\n  --- Character Pool Configuration ---")
    print("  [1] Letters (a-z, A-Z)    — always included")
    print("  [2] Digits  (0-9)         — always included")
    print("  [3] Symbols (@, #, $, !)  — optional\n")

   
    pool = string.ascii_letters + string.digits 

    include_symbols = input(
        "  Include symbols for extra strength? (y/n): "
    ).strip().lower()

    if include_symbols == "y":
        pool += string.punctuation  

    return pool


def generate_password(length: int, pool: str) -> str:
 
    characters = []  

    for _ in range(length):                    
        char = secrets.choice(pool)            
        characters.append(char)             

    password = "".join(characters)        
    return password


def calculate_entropy(length: int, pool_size: int) -> float:
   
    return length * math.log2(pool_size)


def get_strength_label(entropy: float) -> str:
   
    if entropy < ENTROPY_WEAK:
        return "Weak   ⚠"
    elif entropy < ENTROPY_FAIR:
        return "Fair   ~"
    elif entropy < ENTROPY_STRONG:
        return "Strong ✓"
    else:
        return "Very Strong ✓✓"


def display_results(password: str, length: int, pool: str) -> None:
    
    entropy    = calculate_entropy(length, len(pool))
    strength   = get_strength_label(entropy)
    pool_size  = len(pool)

    print("\n" + "=" * 63)
    print("                    GENERATED PASSWORD")
    print("=" * 63)
    print(f"\n   Your Password: {password}\n")
    print("-" * 63)
    print(f"   Length       : {length} characters")
    print(f"   Character Pool: {pool_size} unique characters")
    print(f"   Entropy       : {entropy:.2f} bits  (E = {length} × log₂({pool_size}))")
    print(f"   Strength      : {strength}")
    print("-" * 63)

   
    if entropy < ENTROPY_WEAK:
        print("   ⚠  A modern GPU could crack this in hours.")
    elif entropy < ENTROPY_STRONG:
        print("   ~  Reasonably secure for personal use.")
    else:
        print("   ✓  Secure for millions of years against current hardware.")

    print("=" * 63 + "\n")


def main() -> None:
    print("\n" + "=" * 63)
    print("         DECODELABS — ENTERPRISE PASSWORD GENERATOR")
    print("         Build: 2026 | Programmed by: Sneha Haseja")
    print("=" * 63)


    length = get_password_length()  
    pool   = get_character_pool()    

  
    password = generate_password(length, pool)  

   
    display_results(password, length, pool)      

    
    again = input("  Generate another? (y/n): ").strip().lower()
    if again == "y":
        main()
    else:
        print("\n  Session closed. Stay secure.\n")


if __name__ == "__main__":
    main()