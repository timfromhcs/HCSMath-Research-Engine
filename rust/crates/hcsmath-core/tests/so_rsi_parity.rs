use hcsmath_core::so_rsi::{summarize_records, Record};

#[test]
fn parity_with_python_summarize_records() {
    let records = vec![
        Record::new("closed"),
        Record::new("goals"),
        Record::new("closed"),
        Record::new("error"),
        Record::new("unknown"),
    ];
    let summary = summarize_records(&records);
    assert_eq!(summary.get("closed"), Some(&2));
    assert_eq!(summary.get("error"), Some(&1));
    assert_eq!(summary.get("goals"), Some(&1));
    assert_eq!(summary.get("unknown"), Some(&1));
    assert_eq!(summary.len(), 4);
}

#[test]
fn empty_input_has_empty_summary() {
    assert!(summarize_records(&[]).is_empty());
}
