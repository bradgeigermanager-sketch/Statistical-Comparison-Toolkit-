from statcompare.discovery import discover_schema


def test_discovers_union_of_record_fields_and_missingness():
    report = discover_schema([{"a": 1, "nested": {"x": "v"}}, {"a": 2, "b": True}])
    fields = {field.path: field for field in report.fields}

    assert set(fields) == {"a", "b", "nested", "nested.x"}
    assert fields["b"].missing_count == 1
    assert fields["nested.x"].missing_count == 1


def test_reports_mixed_types_without_coercion():
    report = discover_schema([{"value": 1}, {"value": "1"}])
    field = next(field for field in report.fields if field.path == "value")

    assert field.observed_types == ("int", "str")
    assert any("mixed observed types" in warning for warning in report.warnings)


def test_empty_sequence_is_explicit():
    report = discover_schema([])
    assert report.fields == ()
    assert report.warnings


def test_non_mapping_input_is_not_silently_reinterpreted():
    report = discover_schema([1, 2, 3])
    assert report.fields[0].path == "$"
    assert report.warnings
