//! N_d(L) modulo p = 2^61 - 1 for every L <= LMAX: the finite check of F38.
//!
//! A nonzero residue proves N_d(L) != 0. By the paper's Proposition 4(3), in the Wronskian
//! form of F33,
//!     sum_L N_d(L) x^L / L! = sum_{K >= 0} W_K,   W_K = det[ f^(d-1-j+i) ]_{i,j},   f = T_{K+d-1},
//! where x f'' + (x - K - d + 2) f' - K f = 0. So W_K = sum_r c_r(K, x) V_r with
//! V_r = f^r f'^(d-r), and c_r is a polynomial in 1/x whose K-degree is at most d(d-1).
//!   1. c_r is computed at K = 0 .. d(d-1)+4 and interpolated by Newton's formula. The four
//!      surplus differences must vanish, which checks the degree bound.
//!   2. The coefficients of V_r follow from
//!      x V_r' = r x V_{r-1} + (d-r) K V_{r+1} - (d-r)(x - K - d + 2) V_r.
//! The cost is about LMAX^2 / (2d) steps. The method is the one of GitHub issue #6
//! (J. Fowler's nd_mod.c); this is a separate implementation.
//!
//! Build: rustc -C opt-level=3 -C target-cpu=native analysis/nd_mod.rs -o nd_mod
//! Usage: nd_mod D LMAX [--dump FILE]     (FILE gets one residue per line, L = 0, 1, ...)
use std::sync::atomic::{AtomicUsize, Ordering};

const P: u64 = (1 << 61) - 1;
const BLOCK: usize = 512;

#[inline(always)]
fn red(t: u128) -> u64 {
    let r = (t as u64 & P) + ((t >> 61) as u64 & P) + (t >> 122) as u64;
    let r = (r & P) + (r >> 61);
    if r >= P { r - P } else { r }
}
#[inline(always)]
fn mul(a: u64, b: u64) -> u64 { red(a as u128 * b as u128) }
#[inline(always)]
fn add(a: u64, b: u64) -> u64 { let r = a + b; if r >= P { r - P } else { r } }
fn neg(a: u64) -> u64 { if a == 0 { 0 } else { P - a } }
fn int(v: i64) -> u64 { v.rem_euclid(P as i64) as u64 }
fn pow(mut a: u64, mut e: u64) -> u64 {
    let mut r = 1;
    while e > 0 { if e & 1 == 1 { r = mul(r, a) } a = mul(a, a); e >>= 1 }
    r
}

/// A polynomial in 1/x: entry e is the coefficient of x^-e.
type Poly = Vec<u64>;

fn acc(out: &mut Poly, a: &Poly, b: &Poly, minus: bool) {
    if a.is_empty() || b.is_empty() { return }
    if out.len() < a.len() + b.len() - 1 { out.resize(a.len() + b.len() - 1, 0) }
    for (i, &x) in a.iter().enumerate().filter(|(_, x)| **x != 0) {
        let x = if minus { neg(x) } else { x };
        for (j, &y) in b.iter().enumerate() { out[i + j] = add(out[i + j], mul(x, y)) }
    }
}
/// d/dx x^-e = -e x^-(e+1)
fn dx(a: &Poly) -> Poly {
    let mut o = vec![0; a.len() + 1];
    for (e, &x) in a.iter().enumerate() { o[e + 1] = mul(x, int(-(e as i64))) }
    o
}

/// c_0 .. c_d at this K, by Laplace expansion of the determinant over column sets.
fn forms(d: usize, k: i64) -> Vec<Poly> {
    let (fa, fb) = (vec![0, int(k)], vec![P - 1, int(k + d as i64 - 2)]); // f'' = fa f + fb f'
    let one = vec![1u64];
    let mut der: Vec<(Poly, Poly)> = vec![(one.clone(), vec![]), (vec![], one.clone())]; // f^(n) = a f + b f'
    while der.len() < 2 * d - 1 {
        let (a, b) = der.last().unwrap();
        let (mut na, mut nb) = (dx(a), dx(b));
        acc(&mut na, b, &fa, false);
        acc(&mut nb, b, &fb, false);
        acc(&mut nb, a, &one, false);
        der.push((na, nb));
    }
    let mut cur: Vec<Option<Vec<Poly>>> = vec![None; 1 << d];
    cur[0] = Some(vec![one]);
    for i in 0..d {
        let mut nxt: Vec<Option<Vec<Poly>>> = vec![None; 1 << d];
        for (s, form) in cur.iter().enumerate() {
            let Some(form) = form else { continue };
            for j in (0..d).filter(|j| s >> j & 1 == 0) {
                let minus = (s >> j).count_ones() & 1 == 1;
                let (a, b) = &der[d - 1 - j + i];
                let t = nxt[s | 1 << j].get_or_insert_with(|| vec![vec![]; i + 2]);
                for (r, c) in form.iter().enumerate() {
                    acc(&mut t[r + 1], c, a, minus);
                    acc(&mut t[r], c, b, minus);
                }
            }
        }
        cur = nxt;
    }
    cur.pop().unwrap().unwrap()
}

fn main() {
    let args: Vec<String> = std::env::args().collect();
    let d: usize = args[1].parse().unwrap();
    let lmax: usize = args[2].parse().unwrap();
    let threads = std::thread::available_parallelism().map_or(1, |n| n.get());
    let deg = d * (d - 1);
    let nodes = deg + 5;

    // 1. the forms at the nodes, and their forward differences
    let next = AtomicUsize::new(0);
    let mut vals: Vec<(usize, Vec<Poly>)> = std::thread::scope(|sc| {
        let hs: Vec<_> = (0..threads).map(|_| sc.spawn(|| {
            let mut mine = vec![];
            loop {
                let k = next.fetch_add(1, Ordering::Relaxed);
                if k >= nodes { return mine }
                mine.push((k, forms(d, k as i64)));
            }
        })).collect();
        hs.into_iter().flat_map(|h| h.join().unwrap()).collect()
    });
    vals.sort_by_key(|v| v.0);
    let width = vals.iter().flat_map(|v| v.1.iter().map(|c| c.len())).max().unwrap();
    let mut terms: Vec<(usize, usize, Vec<u64>)> = vec![]; // (r, e, Newton coefficients in K)
    for r in 0..=d {
        for e in 0..width {
            let mut v: Vec<u64> = vals.iter().map(|x| *x.1[r].get(e).unwrap_or(&0)).collect();
            for j in 1..nodes { for k in (j..nodes).rev() { v[k] = add(v[k], neg(v[k - 1])) } }
            assert!(v[deg + 1..].iter().all(|&x| x == 0), "K-degree above d(d-1)");
            v.truncate(deg + 1);
            if v.iter().any(|&x| x != 0) { terms.push((r, e, v)) }
        }
    }
    let emax = terms.iter().map(|t| t.1).max().unwrap();

    let m = lmax + emax + d * d + 10;
    let mut inv = vec![0u64, 1];
    for i in 2..=m as u64 { let v = mul(P - P / i, inv[(P % i) as usize]); inv.push(v) }
    let mut invf = vec![1u64];
    for i in 1..=m { let v = mul(invf[i - 1], inv[i]); invf.push(v) }

    // 2. sum over K; W_K = O(x^(dK)), so K <= LMAX / d is enough
    let next = AtomicUsize::new(0);
    let egf = std::thread::scope(|sc| {
        let hs: Vec<_> = (0..threads).map(|_| sc.spawn(|| {
            let mut et = vec![0u64; lmax + 1];
            let mut sum = vec![0u128; BLOCK];
            loop {
                let k = next.fetch_add(1, Ordering::Relaxed);
                if k > lmax / d { return et }
                if k > 0 && k % 5000 == 0 { eprintln!("K = {k} of {}", lmax / d) }
                let s1 = k + d - 2; // f' = x^s1/s1! + ..., V_r = O(x^(d s1 + r))
                let base = d * s1;
                if base > lmax + emax { continue }
                let nu = lmax + emax - base;
                let mut binom = vec![1u64];
                for j in 1..=deg { let b = mul(mul(binom[j - 1], int(k as i64 - j as i64 + 1)), inv[j]); binom.push(b) }
                let mut v = vec![vec![0u64; nu + 1]; d + 1];
                v[0][0] = pow(invf[s1], d as u64);
                for n in 1..=nu {
                    let mut up = 0; // v[r + 1][n]
                    for r in (0..=d).rev() {
                        let q = (d - r) as u128;
                        let mut t = q * (P - v[r][n - 1]) as u128 + q * k as u128 * up as u128;
                        if r > 0 { t += r as u128 * v[r - 1][n - 1] as u128 }
                        up = mul(red(t), inv[n + r * s1]);
                        v[r][n] = up;
                    }
                }
                let lo = d * k;
                let cs: Vec<u64> = terms.iter().map(|(_, _, c)|
                    c.iter().zip(&binom).fold(0, |s, (&a, &b)| add(s, mul(a, b)))).collect();
                // in blocks of l that stay in cache: whole-range sweeps run at memory speed
                let mut from = lo;
                while from <= lmax {
                    let to = (from + BLOCK).min(lmax + 1);
                    let sum = &mut sum[..to - from];
                    sum.fill(0);
                    for (cnt, ((r, e, _), &c)) in terms.iter().zip(&cs).enumerate() {
                        if cnt % 32 == 31 { for x in sum.iter_mut() { *x = red(*x) as u128 } }
                        // coefficient of x^l: v[r][l + e - base]
                        let first = from.max(base.saturating_sub(*e));
                        if first >= to { continue }
                        let src = &v[*r][first + e - base..to + e - base];
                        for (x, &y) in sum[first - from..].iter_mut().zip(src) { *x += c as u128 * y as u128 }
                    }
                    for (i, x) in sum.iter().enumerate() { et[from + i] = add(et[from + i], red(*x)) }
                    from = to;
                }
            }
        })).collect();
        let mut tot = vec![0u64; lmax + 1];
        for h in hs { for (a, b) in tot.iter_mut().zip(h.join().unwrap()) { *a = add(*a, b) } }
        tot
    });

    let mut f = 1;
    let res: Vec<u64> = egf.iter().enumerate().map(|(l, &e)| { if l > 0 { f = mul(f, l as u64) } mul(e, f) }).collect();
    let signed = |r: u64| if r > P / 2 { r as i64 - P as i64 } else { r as i64 };
    println!("N_{d}(0..11) = {:?}", res.iter().take(12).map(|&r| signed(r)).collect::<Vec<_>>());
    let zeros: Vec<usize> = (0..=lmax).filter(|&l| res[l] == 0).collect();
    println!("d = {d}: {} of the residues N_{d}(L) mod 2^61 - 1, L <= {lmax}, are zero {zeros:?}", zeros.len());
    if let Some(i) = args.iter().position(|a| a == "--dump") {
        std::fs::write(&args[i + 1], res.iter().map(|r| r.to_string() + "\n").collect::<String>()).unwrap();
    }
    if !zeros.is_empty() { std::process::exit(1) }
}
