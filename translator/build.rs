fn main() {
    cc::Build::new()
        .file("src/loi.c")
        .compile("loi");
    println!("cargo:rerun-if-changed=src/loi.c");
}
