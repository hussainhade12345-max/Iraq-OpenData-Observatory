Iraq Governorates Dataset

Overview

This directory contains structured reference datasets related to the administrative geography of Iraq.

Current Dataset

File: "governorates.csv"

The dataset contains 19 governorate records, with Arabic and English names.

Data Structure

Field| Description
governorate_name_ar| Governorate name in Arabic
governorate_name_en| Governorate name in English
administrative_status| Administrative status
notes| Additional information

Sources and Provenance

The dataset uses the following references:

1. Central Statistical Organization of Iraq — historical administrative statistics covering 18 governorates.
2. Iraqi Ministry of Justice — legal reference concerning the establishment of Halabja as Iraq's 19th governorate in 2025.

See "data/metadata/governorates_sources.csv" for source details.

Important Limitations

- Historical sources may reflect earlier administrative boundaries.
- English spellings may vary between official publications.
- This dataset is an initial reference dataset, not an authoritative boundary database.
- No population figures, coordinates, or administrative codes are included at this stage.

Validation

The dataset is checked using Python validation scripts and automated GitHub Actions workflows.

Status

Early development — subject to source verification and future improvements.
