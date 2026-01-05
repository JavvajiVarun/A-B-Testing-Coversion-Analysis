# Data/generate_data.py
import argparse
import numpy as np
import pandas as pd

def generate_data(n=100000, seed=42):
    np.random.seed(seed)

    user_id = np.arange(1, n + 1)

    variant = np.random.choice(["A", "B"], size=n, p=[0.5, 0.5])

    traffic_sources = ["organic", "paid_search", "social"]
    traffic_source = np.random.choice(traffic_sources, size=n, p=[0.6, 0.25, 0.15])

    segments = ["new", "returning"]
    segment = np.random.choice(segments, size=n, p=[0.7, 0.3])

    base_conversion = {
        ("new", "organic"): 0.02,
        ("new", "paid_search"): 0.03,
        ("new", "social"): 0.015,
        ("returning", "organic"): 0.04,
        ("returning", "paid_search"): 0.06,
        ("returning", "social"): 0.03,
    }

    uplift = 0.005  # treatment effect

    p = []
    for i in range(n):
        base = base_conversion[(segment[i], traffic_source[i])]
        if variant[i] == "A":
            p.append(base)
        else:
            modifier = 1.0
            if traffic_source[i] == "paid_search":
                modifier = 1.5
            elif traffic_source[i] == "social":
                modifier = 0.8
            p.append(base + uplift * modifier)

    converted = np.random.binomial(1, p)

    timestamps = pd.to_datetime("2025-11-01") + pd.to_timedelta(
        np.random.randint(0, 30, size=n), unit="D"
    )

    df = pd.DataFrame({
        "user_id": user_id,
        "timestamp": timestamps,
        "variant": variant,
        "segment": segment,
        "traffic_source": traffic_source,
        "converted": converted,
    })

    return df

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", default="Data/ab_data.csv")
    parser.add_argument("--n", type=int, default=100000)
    parser.add_argument("--seed", type=int, default=42)
    args = parser.parse_args()

    df = generate_data(args.n, args.seed)
    df.to_csv(args.output, index=False)
    print(f"Wrote {len(df)} rows to {args.output}")
