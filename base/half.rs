use std::{env, fs, thread};
const MASK: usize = (1 << 22) - 1;
// A permutation makes the index efficient even for highly structured checks.
// Full syndromes are compared for every positive filter response.
fn index(v: u64) -> usize {
    (v.wrapping_mul(0x9e3779b97f4a7c15) >> 36) as usize
}
fn check(dir: &str, n: usize) -> u64 {
    let h = fs::read_to_string(format!("{dir}/H{n}.txt")).unwrap();
    let mut col = vec![[0u64; 3]; n];
    assert!((39..=46).contains(&h.lines().count()));
    for (r, line) in h.lines().enumerate() {
        let b = line.as_bytes();
        assert_eq!(b.len(), 2 * n + 1);
        assert_eq!(b[n], b'|');
        for i in 0..n {
            for (j, t) in [n + 1 + i, i].into_iter().enumerate() {
                assert!(matches!(b[t], b'0' | b'1'));
                col[i][j] |= ((b[t] - b'0') as u64) << r;
            }
            col[i][2] = col[i][0] ^ col[i][1];
        }
    }
    let count = 1 + n * 3 + n * (n - 1) / 2 * 9 + n * (n - 1) * (n - 2) / 6 * 27;
    let mut ball = Vec::with_capacity(count);
    ball.push(0);
    for i in 0..n {
        for a in col[i] {
            ball.push(a);
            for j in 0..i {
                for b in col[j] {
                    ball.push(a ^ b);
                    for k in 0..j {
                        for c in col[k] {
                            ball.push(a ^ b ^ c);
                        }
                    }
                }
            }
        }
    }
    assert_eq!(ball.len(), count);
    let mut offsets = vec![0u32; MASK + 2];
    let mut filter = vec![0u64; MASK + 1];
    for &v in &ball {
        let t = index(v) & MASK;
        offsets[t] += 1;
        filter[t] |= 1 << (index(v) >> 22);
    }
    let mut prefix = 0;
    for x in &mut offsets {
        prefix += *x;
        *x = prefix;
    }
    let mut sorted = vec![0u64; ball.len()];
    for v in ball {
        let p = &mut offsets[index(v) & MASK];
        *p -= 1;
        sorted[*p as usize] = v;
    }
    for w in offsets.windows(2) {
        let g = &mut sorted[w[0] as usize..w[1] as usize];
        g.sort_unstable();
        assert!(g.windows(2).all(|z| z[0] != z[1]), "ball duplicate {n}");
    }
    let mut shell = 0u64;
    for (lo,hi) in [(0,n/2),(n/2,n)] {
    for i in lo+3..hi {
        for j in lo+2..i {
            for k in lo+1..j {
                for a in col[i] {
                    for b in col[j] {
                        for c in col[k] {
                            let abc = a ^ b ^ c;
                            for d in &col[lo..k] {
                                for &x in d {
                                    shell += 1;
                                    let v = abc ^ x;
                                    let t = index(v) & MASK;
                                    if (filter[t] >> (index(v) >> 22)) & 1 == 1 {
                                        let g =
                                            &sorted[offsets[t] as usize..offsets[t + 1] as usize];
                                        assert!(!g.contains(&v), "shell-ball match {n}");
                                    }
                                }
                            }
                        }
                    }
                }
            }
        }
    }
    }
    let c=|x:usize| (x*(x-1)*(x-2)*(x-3)/24*81) as u64;
    assert_eq!(shell,c(n/2)+c(n-n/2));
    println!("PASS {dir} n={n} distinct_ball={count} shell={shell} shell_ball_matches=0");
    shell
}
fn main() {
    assert!(usize::BITS >= 64);
    let args=env::args().collect::<Vec<_>>();
    for set in args[2..].chunks(3) {let mut handles=Vec::new(); for a in set {let n=a.parse::<usize>().unwrap();let dir=args[1].clone();handles.push(thread::spawn(move || check(&dir,n)));} for h in handles{h.join().unwrap();}}
}
