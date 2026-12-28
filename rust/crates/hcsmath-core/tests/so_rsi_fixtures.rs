use std::collections::BTreeMap;
use std::fs;
use std::path::{Path, PathBuf};

use hcsmath_core::so_rsi::{summarize_records, Record};

const FIXTURES: &str = concat!(env!("CARGO_MANIFEST_DIR"), "/../../fixtures/so_rsi");

fn read_lines(path: &Path) -> Vec<String> {
    fs::read_to_string(path)
        .expect("read fixture file")
        .lines()
        .map(|line| line.trim_end_matches('\r').to_string())
        .filter(|line| !line.is_empty())
        .collect()
}

fn parse_expected(path: &Path) -> BTreeMap<String, usize> {
    let mut expected = BTreeMap::new();
    for line in read_lines(path) {
        let (outcome, count) = line.split_once('\t').expect("expected line is `outcome<TAB>count`");
        expected.insert(outcome.to_string(), count.parse().expect("expected count is a usize"));
    }
    expected
}

fn fixture_dir() -> PathBuf {
    Path::new(FIXTURES).to_path_buf()
}

#[test]
fn fixtures_match_expected_summaries() {
    let dir = fixture_dir();
    let mut inputs: Vec<String> = fs::read_dir(&dir)
        .expect("read fixtures directory")
        .filter_map(|entry| entry.ok())
        .map(|entry| entry.file_name().to_string_lossy().to_string())
        .filter(|name| name.ends_with(".in"))
        .collect();
    inputs.sort();

    let mut expected_names: Vec<String> = fs::read_dir(&dir)
        .expect("read fixtures directory")
        .filter_map(|entry| entry.ok())
        .map(|entry| entry.file_name().to_string_lossy().to_string())
        .filter(|name| name.ends_with(".expected"))
        .collect();
    expected_names.sort();

    assert!(!inputs.is_empty(), "no so_rsi input fixtures found");
    let stems: Vec<String> = inputs.iter().map(|n| n.trim_end_matches(".in").to_string()).collect();
    let expected_stems: Vec<String> = expected_names.iter().map(|n| n.trim_end_matches(".expected").to_string()).collect();
    assert_eq!(stems, expected_stems, "fixture inputs and expected outputs must pair up");

    for name in inputs {
        let stem = name.trim_end_matches(".in");
        let records: Vec<Record> = read_lines(&dir.join(&name)).into_iter().map(Record::new).collect();
        let actual = summarize_records(&records);
        let expected = parse_expected(&dir.join(format!("{stem}.expected")));
        assert_eq!(actual, expected, "fixture `{stem}`");
    }
}