# ============================================================
# CS3081 - Artificial Intelligence
# Lab 2 - Part 2: Knowledge & Propositional Logic
# Name: _______________________
# Student ID: _________________
# ============================================================

# Import our logic helper tools
from logic import Symbol, Not, And, Or, Implication, KB, check_all

# ============================================================
# STEP 1: Define Propositional Symbols
# ============================================================

sara_key  = Symbol("SaraHasKey")
lina_key  = Symbol("LinaHasKey")
lina_seen = Symbol("LinaSeenNearRoom")
lina_guilty = Symbol("LinaIsGuilty")

# NEW (Nora)
nora_key = Symbol("NoraHasKey")
nora_guilty = Symbol("NoraIsGuilty")

# All symbols
all_symbols = [
    "SaraHasKey",
    "LinaHasKey",
    "LinaSeenNearRoom",
    "LinaIsGuilty",
    "NoraHasKey",
    "NoraIsGuilty"
]

# ============================================================
# STEP 2: Build the Knowledge Base
# ============================================================

kb = KB()

# Clue 1: If Lina has a key → Lina is guilty
kb.tell(Implication(lina_key, lina_guilty))

# Clue 2: Sara does NOT have a key
kb.tell(Not(sara_key))

# Clue 3: Lina WAS seen near the room
kb.tell(lina_seen)

# Clue 4: If Lina was seen near the room → Lina has a key
kb.tell(Implication(lina_seen, lina_key))

# NEW CLUE: Nora has a key
kb.tell(nora_key)

# (OPTIONAL – needed if you want Nora to be proven guilty)
# kb.tell(Implication(nora_key, nora_guilty))


# ============================================================
# STEP 3: Ask Questions
# ============================================================

print("=" * 50)
print("  CS3081 Lab 2 – Knowledge Base Detective")
print("=" * 50)

# Lina guilty?
answer = check_all(kb, lina_guilty, all_symbols)

print("\n🔍 Query: Is Lina guilty?")
if answer:
    print("✅ YES – The KB entails that Lina is guilty.\n")
else:
    print("❌ NO – The KB does NOT entail that Lina is guilty.\n")

# Sara has key?
answer2 = check_all(kb, sara_key, all_symbols)

print("🔍 Query: Does Sara have a key?")
if answer2:
    print("✅ YES – The KB entails Sara has a key.\n")
else:
    print("❌ NO – The KB does NOT entail Sara has a key.\n")

# Nora guilty?
answer3 = check_all(kb, nora_guilty, all_symbols)

print("🔍 Query: Is Nora guilty?")
if answer3:
    print("✅ YES – The KB entails that Nora is guilty.\n")
else:
    print("❌ NO – The KB does NOT entail that Nora is guilty.\n")


# ============================================================
# OPTIONAL TEST:
# Comment this line to see the effect:
# kb.tell(lina_seen)
# ============================================================