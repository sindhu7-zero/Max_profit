import streamlit as st
import pandas as pd

# ---------------- BUILDING DATA ---------------- #
BUILDINGS = {
    "T": {"time": 5, "earn": 1500},
    "P": {"time": 4, "earn": 1000},
    "C": {"time": 10, "earn": 2000},
}

# ---------------- LOGIC ---------------- #
def find_all_optimal_solutions(n):
    max_earnings = 0
    solutions = []

    for T in range(n // 5 + 1):
        for P in range(n // 4 + 1):
            for C in range(n // 10 + 1):

                total_time = T * 5 + P * 4 + C * 10
                if total_time >= n:
                    continue

                earnings = (
                    T * (n - total_time) * 1500 +
                    P * (n - total_time) * 1000 +
                    C * (n - total_time) * 2000
                )

                if earnings > max_earnings:
                    max_earnings = earnings
                    solutions = [(T, P, C, total_time)]

                elif earnings == max_earnings:
                    solutions.append((T, P, C, total_time))

    return max_earnings, solutions

# ---------------- STREAMLIT UI ---------------- #
st.set_page_config(page_title="Mars Land Optimizer", layout="centered")

st.title("Mars Land Property Optimization")
st.write("Find all optimal construction plans for maximum earnings.")

n = st.number_input(
    "Enter total time units:",
    min_value=1,
    max_value=50,
    value=7,
    step=1
)

if st.button("Calculate"):
    max_profit, solutions = find_all_optimal_solutions(n)

    st.subheader("Results")
    st.write(f"Maximum Earnings: **${max_profit}**")
    st.write(f"Number of Optimal Solutions: **{len(solutions)}**")

    st.subheader("Optimal Construction Plans")

    if solutions:
        data = []
        for idx, (T, P, C, time_used) in enumerate(solutions, start=1):
            data.append({
                "Solution": idx,
                "Theatre (T)": T,
                "Pub (P)": P,
                "Commercial Park (C)": C,
                "Time Used": f"{time_used}/{n}"
            })

        df = pd.DataFrame(data)
        st.table(df)
    else:
        st.write("No valid construction plan found.")

    st.subheader("Explanation")
    st.write("""
    The program evaluates all possible building combinations.
    Earnings start only after construction is completed.
    The maximum possible earnings are calculated.
    """)
