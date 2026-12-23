import altair as alt
import pandas as pd

df = pd.read_csv("evaluation/performance_results.csv")
avg = df["latency_ms"].mean()

line = alt.Chart(df).mark_line(
    color="#8B3A78", point=True
).encode(
    x=alt.X("run:Q", title="Assessment run"),
    y=alt.Y("latency_ms:Q", title="Processing latency (ms)"),
    tooltip=["run", "latency_ms"]
)

mean = alt.Chart(df).mark_rule(
    color="gray", strokeDash=[6, 4]
).encode(y="mean(latency_ms):Q")

chart = (line + mean).properties(
    width=700,
    height=350,
    title=alt.TitleParams(
        text="DIVA Assessment Processing Latency",
        subtitle=[
            f"30 runs | Mean: {avg:.3f} ms",
            "Target: 2000 ms | Dashed line: mean latency"
        ]
    )
)

chart.save("evaluation/performance_chart.html")
print("Performance chart generated successfully.")
