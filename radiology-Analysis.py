import pandas as pd
import matplotlib.pyplot as plt
# sample data 
data = {"Department":["Neuro","ortho","cardio","Neuro","ortho"],
        "Test":["MRI","X-ray","CT","MRI","ECG"],
        "Patients":[20,15,10,25,18]}
df = pd.DataFrame(data)
print(df)
# Test -wise count graph
test_count =df["Test"].value_counts()
test_count.plot(kind="bar")
plt.title("Test-wise patient count")
plt.xlabel("Test Type")
plt.ylabel("Number of patients")
plt.tight_layout()
plt.show()
# Department -wise patient graph
dept = df.groupby("Department")
["patients"].sum()
dept.plot(kind="bar")
plt.title("Department-wise patients")
plt.xlable("Department")
plt.ylabel("Total patients")
plt.tight_layout()
plt.show()


