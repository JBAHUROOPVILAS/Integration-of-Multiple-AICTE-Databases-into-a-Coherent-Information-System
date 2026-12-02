import pandas as pd

from coherent_information import CoherentInformation


df = pd.read_csv(
    "data/processed/aicte_integrated_data.csv"
)


system = CoherentInformation(df)


result = system.get_coherent_summary(
    "Karnataka",
    "2015-16"
)


print()
print("==========================================")
print("COHERENT INFORMATION TEST")
print("==========================================")
print()

if result is None:

    print("No information found.")

else:

    for key, value in result.items():

        print(
            f"{key}: {value}"
        )

print()
print("==========================================")