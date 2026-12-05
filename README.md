# Enterprise AI Toolkit

An early-stage open-source toolkit for automating routine ERP data checks and reporting. The first tool validates synthetic material master exports locally before they are used in downstream workflows.

## Validate a material master export

Requires Python 3.8 or later. No third-party packages are needed.

```sh
python3 validate_erp_csv.py materials.csv
```

The validator expects a UTF-8 CSV with `material_id`, `description`, and `base_unit` columns. It checks for missing or duplicate headers, blank required values, duplicate material IDs, and rows with the wrong number of fields. Extra named columns are allowed. For semicolon-delimited exports, pass `--delimiter ';'`.

The command exits with 0 when validation passes, 1 when validation finds data issues, and 2 when it cannot read the file. The example data is synthetic.

## Roadmap

- Add configurable validation rules for other ERP export formats.
- Generate summary reports from validation results.
- Document workflows that use AI to explain validation findings.

Licensed under MIT.
