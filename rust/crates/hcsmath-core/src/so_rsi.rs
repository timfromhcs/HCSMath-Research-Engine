use std::collections::BTreeMap;

/// Minimal record shape needed for the Python `summarize_records` parity slice.
#[derive(Debug, Clone, PartialEq, Eq)]
pub struct Record {
    pub outcome: String,
}

impl Record {
    pub fn new(outcome: impl Into<String>) -> Self {
        Self {
            outcome: outcome.into(),
        }
    }
}

/// Count outcomes in sorted-key order, matching Python's `dict(sorted(...))`.
pub fn summarize_records(records: &[Record]) -> BTreeMap<String, usize> {
    let mut counts = BTreeMap::new();
    for record in records {
        *counts.entry(record.outcome.clone()).or_insert(0) += 1;
    }
    counts
}
