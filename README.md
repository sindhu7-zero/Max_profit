# 🏗️ Mars Land Property Optimization

An interactive Streamlit application to determine the optimal mix of properties
that maximizes earnings within a given time constraint.

---

## 📌 Problem Statement

Mr. X owns an unlimited strip of land in Mars Land.
He can construct the following properties:

| Property | Build Time (units) | Earnings per Unit |
|---------|-------------------|------------------|
| Theatre (T) | 5 | $1500 |
| Pub (P) | 4 | $1000 |
| Commercial Park (C) | 10 | $2000 |

### Constraints
- Only one property can be constructed at a time
- Earnings start only after construction is completed
- Construction must finish within the given time units `n`

### Objective
Maximize total earnings after `n` units of time and display **all optimal construction plans**.

---

## 🧠 Key Insight

The problem does not specify any priority among properties.
Therefore, multiple optimal solutions may exist for the same input.

This application:
- Computes the maximum possible earnings
- Displays all construction combinations that achieve this maximum

---

## 🛠️ Approach

1. Iterate through all valid combinations of Theatre, Pub, and Commercial Park.
2. Ensure total construction time is less than the available time.
3. Calculate earnings based on remaining operational time.
4. Track the maximum earnings.
5. Store and display all combinations achieving the maximum earnings.

---

## 🚀 Features

- Simple and clean Streamlit interface
- Displays all optimal solutions
- No forced priority assumptions
- Easy to understand and explain 

---

## 🖥️ Tech Stack

- Python
- Streamlit
- Pandas

---


