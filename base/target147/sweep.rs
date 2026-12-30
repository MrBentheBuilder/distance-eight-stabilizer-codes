use std::{fs,env,io::{BufWriter,Write}};
const BM:usize=(1<<20)-1;
const FM:usize=(1<<17)-1;
#[derive(Clone,Copy,Default)]
struct E {syn:u64,sites:u64,link:u32}
fn main() {
 let p=env::args().nth(1).unwrap();
 let h=fs::read_to_string(format!("p{p}.txt")).unwrap();
 let n=h.lines().next().unwrap().len()/2;
 assert!(n<256 && h.lines().count()<=56);
 let mut a=vec![[0u64;3];n];
 for (r,line) in h.lines().enumerate(){
   assert_eq!(line.len(),2*n+1);let row=line.as_bytes();
   for i in 0..n{
     a[i][0]|=((row[i+n+1]-48) as u64)<<r;
     a[i][1]|=((row[i]-48) as u64)<<r;
     a[i][2]=a[i][0]^a[i][1];
   }
 }
 let mut b=vec![0u32;BM+1];let mut f=vec![0u64;FM+1];
 let mut entries=Vec::<E>::with_capacity(n*n*n*5);
 entries.push(E::default());
 let mut out=BufWriter::new(fs::File::create(format!("w{p}.bin")).unwrap());
 let mut cnt=[0u64;8];let mut lookups=0u64;
 macro_rules! add {($syn:expr,$sites:expr)=>{{
    let syn=$syn; let v=syn as usize;
    let id=entries.len() as u32;
    entries.push(E{syn,sites:$sites,link:b[v&BM]});b[v&BM]=id;
    f[v&FM]|=1u64<<((v>>17)&63);
 }}} 
 add!(0u64,0u64);
 // weight 1,2,3 counted separately via direct test on each prefix
 for i in 0..n{
   for j in i+1..n{for k in j+1..n{for l in k+1..n{
     for (t1,x) in a[i].iter().enumerate(){for (t2,y) in a[j].iter().enumerate(){for (t3,z) in a[k].iter().enumerate(){for (t4,w) in a[l].iter().enumerate(){
       let syn=x^y^z^w;let v=syn as usize;lookups+=1;
       if (f[v&FM]>>((v>>17)&63))&1!=0{
         let mut e=b[v&BM];while e!=0{
           let en=entries[e as usize];if en.syn==syn{
             let tail=((((i*4+t1+1)*1024+j*4+t2+1)*1024+k*4+t3+1)*1024+l*4+t4+1) as u64;
             let size=4+((en.sites>0) as usize+(en.sites>=1024) as usize+(en.sites>=1048576) as usize);
             cnt[size]+=1;out.write_all(&en.sites.to_le_bytes()).unwrap();out.write_all(&tail.to_le_bytes()).unwrap();
           }
           e=en.link;
         }
       }
     }}}}
   }}}
   macro_rules! prefix {($syn:expr,$sites:expr,$w:expr)=>{{
      let syn=$syn;let sites=$sites as u64;
      if syn==0{cnt[$w]+=1;out.write_all(&sites.to_le_bytes()).unwrap();out.write_all(&0u64.to_le_bytes()).unwrap();}
      if i+4<n{add!(syn,sites);}
   }}}
   for (u,&x) in a[i].iter().enumerate(){
     let s1=i*4+u+1;prefix!(x,s1,1);
     for j in 0..i{for (v,&y) in a[j].iter().enumerate(){
       let s2=s1*1024+j*4+v+1;prefix!(x^y,s2,2);
       for k in 0..j{for (t,&z) in a[k].iter().enumerate(){
         let s3=s2*1024+k*4+t+1;prefix!(x^y^z,s3,3);
       }}
     }}
   }
   if i%20==0{eprintln!("i={i} q={lookups} w={cnt:?}");}
 }
 assert_eq!(lookups,(n*(n-1)*(n-2)*(n-3)/24*81) as u64);
 println!("n={n} q={lookups} w={cnt:?}");
}

