# Business Questions

## Context
The hospital is experiencing appointment no-shows that may be leading to under-utilized clinical capacity and indirect revenue exposure.  
This analysis is intended to support **operational and administrative decision-making**, not prediction or optimization.

The following business questions define the **scope and direction** of the project.  
All SQL analysis and dashboard outputs are designed to directly answer one or more of these questions.

---

## 1. How large is the appointment no-show problem in operational terms?

**Purpose**  
To quantify the scale of the problem and determine whether no-shows represent a minor issue or a meaningful operational concern.

**What this answers**
- Overall appointment no-show rate  
- Number and proportion of appointment slots lost due to no-shows  

**Why it matters**  
Hospital management must understand the **magnitude** of the issue before considering scheduling or staffing changes.

---

## 2. Do appointment no-shows follow identifiable time-based patterns?

**Purpose**  
To assess whether no-shows are randomly distributed or concentrated in specific time periods.

**What this answers**
- No-shows by time of day  
- No-shows by appointment date or period  

**Why it matters**  
Identifying time-based patterns can support better scheduling, reminder strategies, or slot management.

---

## 3. Do first-time patients behave differently from repeat patients in terms of no-shows?

**Purpose**  
To evaluate whether patient familiarity with the hospital affects appointment adherence.

**What this answers**
- No-show rates for first-time patients versus repeat patients  
- Contribution of each group to overall no-shows  

**Why it matters**  
Different patient segments may require different communication or follow-up approaches.

---

## 4. Which doctors experience the highest loss of appointment capacity due to no-shows?

**Purpose**  
To understand how no-shows impact individual doctors and overall utilization.

**What this answers**
- Doctor-level exposure to no-shows  
- Uneven distribution of lost appointment slots  

**Why it matters**  
Unequal impact can lead to under-utilization for some doctors and inefficiencies in staffing allocation.

---

## 5. What downstream exposure do no-shows create in treatments and billing?

**Purpose**  
To examine how appointment outcomes affect downstream operational and financial processes.

**What this answers**
- Treatments associated with no-show or cancelled appointments  
- Billing amounts that are pending or failed in relation to appointment outcomes  

**Why it matters**  
This helps assess **revenue realization risk** without assuming guaranteed financial loss.

---

## Scope Notes
- This analysis focuses on **measurement and diagnosis**, not prediction.  
- No machine learning, forecasting, or optimization techniques are used.  
- Findings are interpreted conservatively to avoid overstating impact.

---