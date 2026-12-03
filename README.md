# Aftermarket Fitment Reference

A small OE and fitment reference based on [NodeMotive's public parts catalog](https://www.nodemotive.com/) and supplemental part catalogs for the entries listed under [Fitment verification](#fitment-verification). Use it to look up an example by vehicle, part category, installation position, or OE number and then open its source page for the full catalog entry.

## Included Datasets

| File | Coverage | Key Fields |
| --- | --- | --- |
| [`data/fitment-oe-reference.csv`](data/fitment-oe-reference.csv) | 24 selected public OE records across six Hyundai and Toyota catalog pages | `chassis_code`, `part_category`, `position`, `oe_number`, `reference_url` |
| [`data/fitment-oe-reference.json`](data/fitment-oe-reference.json) | JSON array generated from the CSV | Same fields and records as the CSV |

| Make and model | Chassis code | Recorded years | Part category | Position | OE number |
| --- | --- | --- | --- | --- | --- |
| Hyundai Sonata |  | 2015–2017 | Control Arm | Front Lower Left | `54500-C1000` |
| Hyundai Elantra | MD | 2010–2015 | Tie Rod End | Front Inner | `56540-3X000` |
| Hyundai Accent | RB | 2010–2015 | Tie Rod End | Front Outer Left | `56820-0U000` |
| Toyota Camry | ACV40 | 2006–2011 | Brake Pads | Front | `04465-06090` |

| Field | Meaning |
| --- | --- |
| `make`, `model` | Vehicle make and model for the linked catalog page. |
| `chassis_code` | Chassis or platform code supported by the catalog evidence. An empty value means the dataset has no confirmed code for that entry. |
| `year_start`, `year_end` | Inclusive year bounds. Rows normally use the application years recorded by NodeMotive, including production years where applicable. The exceptions below give their year basis. JSON stores both fields as integers. |
| `part_category` | Catalog category. Tie Rod End covers inner rack ends and outer tie rod ends. |
| `position` | Installation position from the fitment record, product title, or supplemental catalog listed below. |
| `oe_number` | Original-equipment reference in five-plus-five display format, stored as text to preserve leading zeros. |
| `reference_url` | Public NodeMotive catalog page containing the OE record. Its listed years and position may differ for the verified entries below. |

Check the linked catalog entry and any supplemental evidence for the specific vehicle, engine, build date, and other fitment qualifiers.

### Fitment verification

| OE reference | Field verified | Scope and source |
| --- | --- | --- |
| Accent `56820-0U500` / `56820-0U590` | Front outer left / right | [CTR parts catalog, Accent RB](https://ctr-cdn2-e7f6e5bugjh6gfc0.z01.azurefd.net/aftermarket/files/9ca774fd8e539b5b15be693178f4f3ca.pdf#page=803) |
| Elantra `56820-3X000` / `56820-3X090` | Front outer left / right | [CTR parts catalog, Elantra MD](https://ctr-cdn2-e7f6e5bugjh6gfc0.z01.azurefd.net/aftermarket/files/9ca774fd8e539b5b15be693178f4f3ca.pdf#page=827) and [2014 steering diagram](https://www.hyundaioempartsdirect.com/v-2014-hyundai-elantra--se--1-8l-l4-gas/steering--steering-gear-and-linkage) |
| Sonata `54500-3S000` / `54501-3S000` | 2011–2014 model years for both sides | Selected four-door gasoline configurations in the [2011](https://www.hyundaipartsdeal.com/parts-list/2011-hyundai-sonata/chassis/front_suspension_control_arm.html) and [2014](https://www.hyundaipartsdeal.com/parts-list/2014-hyundai-sonata/chassis/front_suspension_control_arm.html) parts diagrams. Check the suspension and tire fit notes. |
| Elantra `54500-AA100` / `54501-AA100` | 2021–2026 model years for both sides | The [left](https://www.hyundaipartsdeal.com/genuine/hyundai-arm-complete-fr-lwr-lh~54500-aa100.html) and [right](https://www.hyundaipartsdeal.com/genuine/hyundai-arm-complete-fr-lwr-rh~54501-aa100.html) catalog entries list matching applications for selected four-door sedan configurations. |
| Tucson `54500-D7000` / `54501-D7000` | TL, 2016–2021 for both sides | Teknorot's vehicle application years for the [left](https://www.teknorot.com/en/product/hy-419s/) and [right](https://www.teknorot.com/en/product/hy-418s/) arms, with the Euro Market qualifier. |

### Regenerate JSON

Edit the CSV and run the converter from the repository root. The script writes the corresponding JSON array.

```bash
python scripts/csv_to_json.py
```

## Normalize an OE number

Use Python 3.8 or newer. The utility removes whitespace and ASCII hyphens, uppercases letters, and validates a common Toyota and Hyundai format of five digits followed by five ASCII letters or digits. It checks syntax only.

```bash
python scripts/normalize_oe.py "54500-C1000"
# 54500C1000

python scripts/normalize_oe.py --hyphenated "04465 06090"
# 04465-06090
```

```python
from scripts.normalize_oe import normalize_oe

assert normalize_oe(" 54500-c1000 ") == "54500C1000"
assert normalize_oe("0446506090", hyphenated=True) == "04465-06090"
```

Invalid input raises `ValueError` in Python or returns exit status 2 on the command line.

## Live Production Catalog Examples

Use the [NodeMotive OE directory](https://www.nodemotive.com/oe-directory) to start with a part number, or browse the catalog pages behind this dataset by vehicle and category.

| Make & Model | Part Category | Live Catalog Page |
| --- | --- | --- |
| Hyundai Sonata | Control Arms | [Hyundai Sonata Control Arms Fitment](https://www.nodemotive.com/fitment/hyundai/sonata/control-arms) |
| Hyundai Elantra | Control Arms | [Hyundai Elantra Control Arms Fitment](https://www.nodemotive.com/fitment/hyundai/elantra/control-arms) |
| Hyundai Tucson | Control Arms | [Hyundai Tucson Control Arms Fitment](https://www.nodemotive.com/fitment/hyundai/tucson/control-arms) |
| Hyundai Elantra | Tie Rod Ends | [Hyundai Elantra Tie Rod Ends Fitment](https://www.nodemotive.com/fitment/hyundai/elantra/tie-rod-ends) |
| Hyundai Accent | Tie Rod Ends | [Hyundai Accent Tie Rod Ends Fitment](https://www.nodemotive.com/fitment/hyundai/accent/tie-rod-ends) |
| Toyota Camry | Brake Pads | [Toyota Camry Brake Pads Fitment](https://www.nodemotive.com/fitment/toyota/camry/brake-pads) |

## License

This repository is available under the [MIT License](LICENSE).
