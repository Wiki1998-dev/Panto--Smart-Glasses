# Power and manufacturing assumptions

[Project home](../README.md) · [Power model](../engineering/Model/estimate.py) · [Full results](../engineering/Model/Scenarios.csv)

## Battery sensitivity

The model assumes two 80 mAh energy equivalents at 3.7 V with 80% usable energy, giving 473.6 mWh. This does not establish a pack configuration. The mixed hour assumes 35 minutes connected idle, 10 minutes of captions, 10 minutes of music and 5 minutes of voice with the displays on.

| Scenario | Mini III pair | Mini II pair |
| --- | ---: | ---: |
| Repeated mixed hour | 7.06 h | 5.52 h |
| Continuous captions | 3.55 h | 2.27 h |
| Music with both displays off | 3.99 h | 3.99 h |
| Voice with displays | 2.07 h | 1.56 h |

All hours are calculated estimates. The [E1 report](../engineering/E1_Report.pdf) explains the radio measurements used as proxies. Real volume, temperature, optical brightness and battery packaging can change the results. Edit a copy of the model to explore other duty cycles.

## Manufacturing scenario

The working budget for 1,000 pairs is **USD 310–530 per pair**. The midpoint is USD 420. There are no binding supplier quotations.

| Cost per pair at 1,000 units | Low USD | High USD |
| --- | ---: | ---: |
| Two projectors and matched waveguides | 180 | 300 |
| Processing, Bluetooth, audio and PCBs | 45 | 75 |
| Power and storage | 10 | 20 |
| Frame and hinges | 35 | 65 |
| Assembly, alignment and testing | 40 | 70 |
| **Total** | **310** | **530** |

Earlier planning allowances were USD 1,000–2,500 for one hardware prototype or USD 450–700 per pair at 100 units. These figures exclude engineering time, tooling, certification, shipping and taxes. Confirm optical module prices, yield and assembly quotes before using these figures for purchasing.

[Wellsenn’s Even G1 teardown](https://wellsenn.com/en/research/even-g1-ai-glasses-teardown-bom-cost-analysis) is a comparison for the importance of optics. Its estimates describe a different product. See the [JBD development kit](https://www.jb-display.com/product_des/13.html) and [technical checklist](../engineering/Requests/JBD_request.txt) for the next inquiry.
