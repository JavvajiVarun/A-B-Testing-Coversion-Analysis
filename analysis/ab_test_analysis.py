import argparse
import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from statsmodels.stats.proportion import proportions_ztest

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True)
    parser.add_argument("--output_dir", default="results")
    args = parser.parse_args()

    os.makedirs(args.output_dir, exist_ok=True)

    df = pd.read_csv(args.input)

    summary = df.groupby("variant")["converted"].agg(["sum", "count"])
    summary["rate"] = summary["sum"] / summary["count"]

    count = summary["sum"].values
    nobs = summary["count"].values
    stat, pval = proportions_ztest(count, nobs)

    with open(os.path.join(args.output_dir, "summary.txt"), "w") as f:
        f.write("Conversion by Variant\n")
        f.write(summary.to_string())
        f.write("\n\n")
        f.write(f"Z-statistic: {stat:.4f}\n")
        f.write(f"P-value: {pval:.6f}\n")

    summary["rate"].plot(kind="bar", title="Conversion Rate by Variant")
    plt.ylabel("Conversion Rate")
    plt.tight_layout()
    plt.savefig(os.path.join(args.output_dir, "conversion_by_variant.png"))
    plt.close()

    print("Analysis complete. Results saved in:", args.output_dir)

if __name__ == "__main__":
    main()
