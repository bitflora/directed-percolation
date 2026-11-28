//! Validate the per-prime JSONL before resuming or appending to it.
use serde_json::Value;
use std::collections::HashSet;
use std::fs::{File, OpenOptions};
use std::io::{self, Read, Seek, SeekFrom, Write};
use std::path::Path;

#[derive(Eq, Hash, PartialEq)]
struct Record {
    model: String,
    order: usize,
    prime: u64,
    moments: Option<u64>,
}

fn identity(v: &Value) -> Option<Record> {
    let model = v["model"].as_str()?;
    let order = usize::try_from(v["n"].as_u64()?).ok()?;
    let len = order.checked_add(1)?;
    let prime = v["prime"].as_u64()?;
    let moments = v.get("moments").map(Value::as_u64);
    let names: &[&str] = match (model, moments) {
        ("bond_wall", None) => &["T", "S", "mx1", "mx2", "mt1", "mt2"],
        ("bond" | "site", Some(Some(1))) => &["S", "mu01", "mu02"],
        ("bond" | "site", Some(Some(3))) => &["S", "mu01", "mu02", "mu20"],
        _ => return None,
    };
    for &name in names {
        let a = v[name].as_array()?;
        if a.len() != len || !a.iter().all(|x| x.as_u64().is_some_and(|r| r < prime)) {
            return None;
        }
    }
    Some(Record {
        model: model.into(),
        order,
        prime,
        moments: moments.flatten(),
    })
}

fn locked(path: &Path) -> io::Result<File> {
    let f = OpenOptions::new()
        .create(true)
        .truncate(false)
        .read(true)
        .write(true)
        .open(path)?;
    f.lock()?;
    Ok(f)
}

// Leaves the cursor at the end of the last complete line.
fn scan(f: &mut File, path: &Path) -> io::Result<HashSet<Record>> {
    let mut bytes = Vec::new();
    f.read_to_end(&mut bytes)?;
    let mut start = 0;
    let mut records = HashSet::new();
    for line in bytes.split_inclusive(|&b| b == b'\n') {
        let terminated = line.ends_with(b"\n");
        if !line.iter().all(u8::is_ascii_whitespace) {
            match serde_json::from_slice::<Value>(line) {
                Ok(v) => {
                    let record = identity(&v).ok_or_else(|| {
                        io::Error::new(
                            io::ErrorKind::InvalidData,
                            format!("invalid prime record at byte {start} in {}", path.display()),
                        )
                    })?;
                    records.insert(record);
                }
                Err(e) if !terminated && e.is_eof() => {
                    f.set_len(start)?;
                    f.seek(SeekFrom::Start(start))?;
                    eprintln!("removed incomplete final record from {}", path.display());
                    break;
                }
                Err(e) => {
                    return Err(io::Error::new(
                        io::ErrorKind::InvalidData,
                        format!("invalid JSON at byte {start} in {}: {e}", path.display()),
                    ))
                }
            }
        }
        if !terminated {
            f.write_all(b"\n")?;
        }
        start += line.len() as u64;
    }
    Ok(records)
}

pub fn completed(
    path: &Path,
    model: &str,
    order: usize,
    moments: Option<u64>,
) -> io::Result<HashSet<u64>> {
    let mut f = locked(path)?;
    Ok(scan(&mut f, path)?
        .into_iter()
        .filter(|r| r.model == model && r.order == order && r.moments == moments)
        .map(|r| r.prime)
        .collect())
}

pub fn append(path: &Path, line: &str, resume: bool) -> io::Result<()> {
    let mut f = locked(path)?;
    let done = scan(&mut f, path)?;
    if resume {
        // A second worker may have finished this prime since startup.
        let v = serde_json::from_str(line)?;
        if done.contains(&identity(&v).expect("invalid generated prime record")) {
            return Ok(());
        }
    }
    writeln!(f, "{line}")
}
