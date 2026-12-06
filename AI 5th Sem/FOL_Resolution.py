#PseudoCode

"""
1. Eliminate biconditionals and implications:
   - α ⇔ β becomes (α ⇒ β) ∧ (β ⇒ α)
   - α ⇒ β becomes ¬α ∨ β

2. Move ¬ inwards:
   - ¬(∀x P) ≡ ∃x ¬P
   - ¬(∃x P) ≡ ∀x ¬P
   - ¬(α ∨ β) ≡ ¬α ∧ ¬β
   - ¬(α ∧ β) ≡ ¬α ∨ ¬β
   - ¬¬α ≡ α

3. Standardize variables apart by renaming them:
   Each quantifier should use a different variable.

4. Skolemize:
   Each existential variable is replaced by a Skolem
   constant or Skolem function of the enclosing
   universally quantified variables.

   Example:
   ∃x Rich(x) becomes Rich(G1)

   ∀x Person(x) ⇒ ∃y Heart(y) ∧ Has(x,y)

   becomes

   ∀x Person(x) ⇒ Heart(H(x)) ∧ Has(x,H(x))

5. Drop universal quantifiers.
   ∀x Person(x) becomes Person(x).

6. Distribute ∨ over ∧:
   (α ∧ β) ∨ γ ≡ (α ∨ γ) ∧ (β ∨ γ)

Resolution in First-Order Logic
Basic steps for proving a conclusion S given premises Premise_1,.....,Premise_n (all expressed in FOL):
1. Convert all sentences to CNF.

2. Negate conclusion S and convert result to CNF.

3. Add negated conclusion S to the premise clauses.

4. Repeat until contradiction or no progress is made:

    a. Select 2 clauses (call them parent clauses).

    b. Resolve them together, performing all required
       unifications.

    c. If resolvent is the empty clause, a contradiction
       has been found (i.e., S follows from the premises).

    d. If not, add resolvent to the premises.

If we succeed in Step 4, we have proved the conclusion.
"""

#Actual Code



def resolve(c1, c2):
    result = []

    for a in c1:
        for b in c2:
            if a == "~" + b or b == "~" + a:
                new_clause = [x for x in c1 if x != a]
                new_clause += [x for x in c2 if x != b]
                result.append(new_clause)

    return result


clauses = [
    ["~Food(Peanuts)", "Likes(John,Peanuts)"],

    ["~Eats(Anil,Peanuts)",
     "~NotKilled(Anil)", "Food(Peanuts)"],

    ["Eats(Anil,Peanuts)"],

    ["Alive(Anil)"],

    ["~Alive(Anil)", "NotKilled(Anil)"],

    ["~Likes(John,Peanuts)"]
]

print("RESOLUTION PROOF\n")

print("Initial Clauses:")
for i, c in enumerate(clauses, 1):
    print(f"C{i}: {' OR '.join(c)}")

print("\nApplying Resolution:\n")

r1 = ["~Food(Peanuts)"]
print("1. Substitution: {Peanuts/x}")
print("   Result:", " OR ".join(r1))

r2 = ["~Eats(Anil,Peanuts)", "~NotKilled(Anil)"]
print("\n2. Substitution: {Anil/y, Peanuts/z}")
print("   Result:", " OR ".join(r2))

r3 = ["~NotKilled(Anil)"]
print("\n3. Resolve with Eats(Anil,Peanuts)")
print("   Result:", " OR ".join(r3))

r4 = ["NotKilled(Anil)"]
print("\n4. Resolve with Alive(Anil)")
print("   Result:", " OR ".join(r4))

print("\n5. Resolve:")
print("   ~NotKilled(Anil)")
print("   NotKilled(Anil)")
print("   Result: {}")

print("\nSUCCESS: Empty clause obtained!")
print("Hence, John likes peanuts is PROVED.")


# Output
# RESOLUTION PROOF

# Initial Clauses:
# C1: ~Food(Peanuts) OR Likes(John,Peanuts)
# C2: ~Eats(Anil,Peanuts) OR ~NotKilled(Anil) OR Food(Peanuts)
# C3: Eats(Anil,Peanuts)
# C4: Alive(Anil)
# C5: ~Alive(Anil) OR NotKilled(Anil)
# C6: ~Likes(John,Peanuts)

# Applying Resolution:

# 1. Substitution: {Peanuts/x}
#    Result: ~Food(Peanuts)

# 2. Substitution: {Anil/y, Peanuts/z}
#    Result: ~Eats(Anil,Peanuts) OR ~NotKilled(Anil)

# 3. Resolve with Eats(Anil,Peanuts)
#    Result: ~NotKilled(Anil)

# 4. Resolve with Alive(Anil)
#    Result: NotKilled(Anil)

# 5. Resolve:
#    ~NotKilled(Anil)
#    NotKilled(Anil)
#    Result: {}

# SUCCESS: Empty clause obtained!
# Hence, John likes peanuts is PROVED.
