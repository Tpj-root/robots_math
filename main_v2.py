
# ==========================================
# ROBOT BUSINESS GROWTH SIMULATOR
# ==========================================

# -------- CHANGE THESE VALUES --------

INITIAL_ROBOTS = 100
TARGET_ROBOTS = 200

ROBOT_COST = 100000

DAILY_INCOME = 100
DAILY_EXPENSE = 0

INITIAL_CASH = 0

# -------- INITIAL VALUES --------

robots = INITIAL_ROBOTS
cash = INITIAL_CASH
days = 0

total_income = 0
total_expenses = 0
total_robots_bought = 0

# Initial net worth
old_net_worth = (robots * ROBOT_COST) + cash

print("\n========== ROBOT BUSINESS SIMULATION ==========")

print(f"Initial robots : {INITIAL_ROBOTS}")
print(f"Target robots  : {TARGET_ROBOTS}")
print(f"Robot cost     : Rs.{ROBOT_COST:,}")

print("\n========== ROBOT PURCHASE REPORT ==========")

# -------- DAILY SIMULATION --------

while robots < TARGET_ROBOTS:

    days += 1

    # Daily income and expenses
    daily_income = robots * DAILY_INCOME
    daily_expenses = robots * DAILY_EXPENSE

    daily_profit = daily_income - daily_expenses

    cash += daily_profit

    total_income += daily_income
    total_expenses += daily_expenses

    # Purchase new robots
    while cash >= ROBOT_COST and robots < TARGET_ROBOTS:

        cash -= ROBOT_COST

        robots += 1
        total_robots_bought += 1

        # New robot value
        new_robot_value = ROBOT_COST

        # Current net worth
        new_net_worth = (robots * ROBOT_COST) + cash

        # Net worth growth
        growth_value = new_net_worth - old_net_worth

        if old_net_worth > 0:
            growth_percentage = (growth_value / old_net_worth) * 100
        else:
            growth_percentage = 0

        # Display purchase report
        print(f"\nDay {days:5} | New robot purchased")

        print(f"Total robots       : {robots}")
        print(f"New robot value    : Rs.{new_robot_value:,.2f}")
        print(f"Previous net worth : Rs.{old_net_worth:,.2f}")
        print(f"Current net worth  : Rs.{new_net_worth:,.2f}")
        print(f"Growth value       : Rs.{growth_value:,.2f}")
        print(f"Growth percentage  : {growth_percentage:.2f}%")
        print(f"Remaining cash     : Rs.{cash:,.2f}")

        # Update previous net worth
        old_net_worth = new_net_worth


# -------- FINAL REPORT --------

final_net_worth = (robots * ROBOT_COST) + cash

print("\n========== FINAL RESULTS ==========")

print(f"Total days          : {days:,}")
print(f"Total robots        : {robots}")
print(f"New robots purchased: {total_robots_bought}")

print(f"Total income        : Rs.{total_income:,.2f}")
print(f"Total expenses      : Rs.{total_expenses:,.2f}")

print(f"Final robot value   : Rs.{robots * ROBOT_COST:,.2f}")
print(f"Remaining cash      : Rs.{cash:,.2f}")
print(f"Final net worth     : Rs.{final_net_worth:,.2f}")

print("\n========== SIMULATION COMPLETE ==========")
