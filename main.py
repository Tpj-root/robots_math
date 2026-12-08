
# ==========================================
# ROBOT BUSINESS GROWTH SIMULATOR
# ==========================================

# -------- CHANGE THESE VALUES IN FUTURE --------

INITIAL_ROBOTS = 10          # Robots you already own
TARGET_ROBOTS = 200           # Final target

ROBOT_COST = 100000           # Cost of one robot (₹1 lakh)

DAILY_INCOME = 100            # Income per robot per day (₹)

DAILY_EXPENSE = 0             # Expense per robot per day (₹)
                              # Fuel + service + maintenance

INITIAL_CASH = 0              # Extra available cash

# -------- SIMULATION STARTS HERE --------

robots = INITIAL_ROBOTS
cash = INITIAL_CASH
days = 0

total_income = 0
total_expenses = 0
total_robots_bought = 0

print("\n========== ROBOT BUSINESS SIMULATION ==========")

print(f"Initial robots : {INITIAL_ROBOTS}")
print(f"Target robots  : {TARGET_ROBOTS}")
print(f"Robot cost     : Rs.{ROBOT_COST:,}")
print(f"Daily income   : Rs.{DAILY_INCOME}")
print(f"Daily expense  : Rs.{DAILY_EXPENSE}")

print("\n========== GROWTH REPORT ==========")

# Simulate one day at a time

while robots < TARGET_ROBOTS:

    days += 1

    # Calculate daily income and expenses
    daily_income = robots * DAILY_INCOME
    daily_expenses = robots * DAILY_EXPENSE

    # Calculate daily profit
    daily_profit = daily_income - daily_expenses

    # Add profit to available cash
    cash += daily_profit

    total_income += daily_income
    total_expenses += daily_expenses

    # Buy new robots whenever enough money is available
    while cash >= ROBOT_COST and robots < TARGET_ROBOTS:

        cash -= ROBOT_COST

        robots += 1
        total_robots_bought += 1

        print(
            f"Day {days:5} | "
            f"New robot purchased | "
            f"Total robots: {robots:3} | "
            f"Remaining cash: Rs.{cash:,.0f}"
        )

# -------- FINAL REPORT --------

print("\n========== FINAL RESULTS ==========")

print(f"Total days          : {days:,}")
print(f"Total robots        : {robots}")
print(f"New robots purchased: {total_robots_bought}")

print(f"Total income        : Rs.{total_income:,.2f}")
print(f"Total expenses      : Rs.{total_expenses:,.2f}")

print(f"Robot purchase cost : Rs.{total_robots_bought * ROBOT_COST:,.2f}")

print(f"Remaining cash      : Rs.{cash:,.2f}")

print("\n========== SIMULATION COMPLETE ==========")
