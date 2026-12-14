#Import libraries and define variables
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Maryland fiscal data
budget_deficit = 3_000_000_000
tax_rate = 0.06

# Illustrative assumptions, not official estimates
revenue_low = 11_300_000
revenue_high = 22_000_000

# Implied taxable equipment purchases
base_low = revenue_low / tax_rate
base_high = revenue_high / tax_rate

print(f"Lower tax base: ${base_low:,.2f}")
print(f"Upper tax base: ${base_high:,.2f}")

# Revenue sensitivity analysis
reductions = np.array([0, 0.10, 0.20, 0.30])

df = pd.DataFrame({
    "Investment Reduction (%)": reductions * 100,
    "Revenue Low ($M)": revenue_low * (1 - reductions) / 1e6,
    "Revenue High ($M)": revenue_high * (1 - reductions) / 1e6
})

# Percentage of budget deficit covered
df["Deficit Covered Low (%)"] = (
    df["Revenue Low ($M)"] * 1e6 / budget_deficit * 100
)

df["Deficit Covered High (%)"] = (
    df["Revenue High ($M)"] * 1e6 / budget_deficit * 100
)

print(df.round(3))

# Export results
df.to_csv("revenue_projections.csv", index=False)

# Visualization
plt.figure(figsize=(10, 6))

plt.plot(reductions * 100, df["Revenue Low ($M)"],
         marker="o", label="Lower estimate")

plt.plot(reductions * 100, df["Revenue High ($M)"],
         marker="o", label="Upper estimate")

plt.xlabel("Reduction in Equipment Purchases (%)")
plt.ylabel("Annual Revenue ($ Millions)")
plt.title("Maryland AI Tax Revenue Sensitivity Analysis")
plt.legend()
plt.grid(alpha=0.3)
plt.tight_layout()
plt.savefig("revenue_sensitivity.png", dpi=300)
plt.show()
