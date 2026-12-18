# Reward design for satellite–terrestrial RSMA

[中文说明](README.zh-CN.md) · [Check the statistics](verify.py) · [Simulation data](data/)

What should a scheduler learn when one receiver fails to decode the common stream? In this simulator, one or two failed receivers yield the same zero common rate. The SIC violation fraction distinguishes those cases.

Literature–code retrieval links physical definitions to simulator statistics. Skills organize candidate generation, checks and revisions between runs. Within a run, DQN selects stations and PPO splits power under a fixed reward.

![Simulation results](results.png)

## Findings

At 50 dBm per resource block, D2 improved mean sum rate by **4.17%** over D0 on five development seeds. QoS and SIC violations fell by 5.660 and 27.620 percentage points. The plot shows 100-step blocks. Reported comparisons use steps 4001–5000.

| New training seeds | Rate (bit/s/Hz) | Joint violation rate |
|---|---:|---:|
| D0 · Original | 7.7168 | 44.835% |
| D1 · Initial | 7.7007 | 19.345% |
| D2 · Refined | 7.8571 | 20.320% |
| D3 · No retrieval | 6.0942 | 59.410% |

D2 achieves the highest mean rate while D1 has the lowest joint violation rate. These runs vary training seeds on the same channel samples. D3 also differs in reward structure and feedback.

[Candidate formulas](data/development.md) use historical IDs D0, D2, D4 and D12 for paper labels D0, D1, D2 and D3 respectively. G denotes resource-block rate, v and s denote QoS and SIC violation fractions, and q denotes relative QoS shortfall. [Seed pairs](data/development_seeds.md), [new seeds](data/new_seeds.csv), [training](data/training.csv) and [power sweep](data/power.csv) use paper labels. A joint violation counts either failure once. Columns ending in pct are percentages.

Baseline reference: [Huang et al., IEEE Transactions on Communications](https://doi.org/10.1109/TCOMM.2023.3331021).

## Run the analysis

This companion includes archived results and analysis scripts. From this folder, use Python 3.10+ to check the statistics without training or external services. Matplotlib is only needed to regenerate the figure.

~~~bash
python verify.py
python -m pip install matplotlib
python plot.py
~~~
