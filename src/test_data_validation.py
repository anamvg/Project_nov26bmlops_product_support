
from data.load_data import load_all_datasets

from data.validate_data import (
    validate_required_columns,
    validate_unique_identifiers,
    validate_references,
    detect_version_mismatches,
    validate_required_values,
)

datasets = load_all_datasets()

errors = []

errors.extend(validate_required_columns(datasets))
errors.extend(validate_unique_identifiers(datasets))
errors.extend(validate_references(datasets))
errors.extend(validate_required_values(datasets))

if errors:
    print("VALIDATION FAILED")

    for error in errors:
        print(f"- {error}")

else:
    print("VALIDATION PASSED")
    print("1. Required columns: OK")
    print("2. Unique identifiers: OK")
    print("3. Referential integrity: OK")
    print("4. Required values: OK")
mismatches = detect_version_mismatches(datasets)

print("\nPRODUCT VERSION MISMATCHES")

if mismatches.empty:
    print("No mismatches detected.")

else:
    print(mismatches.to_string(index=False))

validate_required_values,

