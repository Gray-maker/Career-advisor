class RuleBasedSystem:
    def __init__(self):
        self.facts = set()
        self.rules = []

    def add_fact(self, fact):
        self.facts.add(fact)

    def add_rule(self, conditions, conclusion, priority=1):
        self.rules.append((set(conditions), conclusion, priority))

    def forward_chaining(self):
        print("\n--- Starting Forward Chaining ---")
        changed = True
        while changed:
            changed = False
            # Conflict resolution: higher priority first
            self.rules.sort(key=lambda x: x[2], reverse=True)

            for conditions, conclusion, _ in self.rules:
                if conditions.issubset(self.facts) and conclusion not in self.facts:
                    self.facts.add(conclusion)
                    print(f"[Derived]: {conclusion}")
                    changed = True
        return self.facts

    def backward_chaining(self, goal, visited=None):
        if visited is None:
            visited = set()
        
        if goal in self.facts:
            return True
        
        # Prevent infinite loops in recursive calls
        if goal in visited:
            return False
        visited.add(goal)

        for conditions, conclusion, _ in self.rules:
            if conclusion == goal:
                if all(self.backward_chaining(cond, visited) for cond in conditions):
                    self.facts.add(goal)
                    return True
        return False

# Initialize System
system = RuleBasedSystem()

# 25 FACTS (Interests/Skills)
# 1. likes_math, 2. likes_programming, 3. likes_problem_solving, 4. likes_teaching, 
# 5. likes_helping_people, 6. likes_design, 7. likes_creativity, 8. likes_business, 
# 9. likes_numbers, 10. likes_biology, 11. likes_chemistry, 12. likes_research, 
# 13. good_communication, 14. team_player, 15. analytical_thinking, 16. likes_writing,
# 17. likes_drawing, 18. likes_law, 19. likes_politics, 20. likes_logic,
# 21. likes_outdoor, 22. likes_sports, 23. likes_finance, 24. likes_security, 25. likes_hardware

#  RULES 
# Career Identification Rules (Priority 3)
system.add_rule(['likes_math', 'likes_programming'], 'software_engineer', 3)
system.add_rule(['likes_problem_solving', 'analytical_thinking'], 'data_scientist', 3)
system.add_rule(['likes_teaching', 'good_communication'], 'teacher', 3)
system.add_rule(['likes_helping_people', 'likes_biology'], 'nurse', 3)
system.add_rule(['likes_creativity', 'likes_design'], 'graphic_designer', 3)
system.add_rule(['likes_business', 'likes_numbers'], 'accountant', 3)
system.add_rule(['likes_research', 'likes_chemistry'], 'chemist', 3)
system.add_rule(['likes_writing', 'good_communication'], 'journalist', 3)
system.add_rule(['likes_law', 'likes_politics'], 'lawyer', 3)
system.add_rule(['likes_math', 'likes_finance'], 'investment_banker', 3)
system.add_rule(['likes_drawing', 'likes_creativity'], 'architect', 3)
system.add_rule(['likes_logic', 'likes_security'], 'cybersecurity_analyst', 3)
system.add_rule(['likes_outdoor', 'likes_biology'], 'ecologist', 3)
system.add_rule(['likes_hardware', 'likes_programming'], 'robotics_engineer', 3)
system.add_rule(['likes_sports', 'likes_biology'], 'physiotherapist', 3)

# Categorization Rules (Priority 2)
system.add_rule(['software_engineer'], 'IT_sector', 2)
system.add_rule(['data_scientist'], 'Data_Science_sector', 2)
system.add_rule(['teacher'], 'Education_sector', 2)
system.add_rule(['nurse'], 'Healthcare_sector', 2)
system.add_rule(['accountant'], 'Finance_sector', 2)
system.add_rule(['lawyer'], 'Legal_sector', 2)

# Final Recommendation Rules (Priority 1)
system.add_rule(['IT_sector'], 'recommend_tech_career', 1)
system.add_rule(['Data_Science_sector'], 'recommend_tech_career', 1)
system.add_rule(['Healthcare_sector'], 'recommend_medical_career', 1)
system.add_rule(['Finance_sector'], 'recommend_corporate_career', 1)

# --- TEST EXECUTION ---
if __name__ == "__main__":
    # Input initial facts
    initial_inputs = ['likes_math', 'likes_programming', 'likes_problem_solving', 'analytical_thinking']
    for f in initial_inputs:
        system.add_fact(f)
    
    # Run Forward Chaining
    system.forward_chaining()
    
    # Run Backward Chaining test
    goal = 'recommend_tech_career'
    print(f"\nChecking Goal '{goal}' via Backward Chaining...")
    if system.backward_chaining(goal):
        print(f"Result: The career goal '{goal}' is achievable for this user.")
    else:
        print(f"Result: Goal not achievable.")