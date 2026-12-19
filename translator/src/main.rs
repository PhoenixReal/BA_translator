use std::env;
use std::ffi::{CString, c_char};

unsafe extern "C" {
    fn do_dai_cau(str: *const c_char) -> i32;
}

fn main() {
    let args: Vec<String> = env::args().collect();
     if args.len() > 1 {
         let meaning = args[1].to_lowercase();
         let c_cau = CString::new(args[1].as_str()).unwrap();
         let diem_c = unsafe { do_dai_cau(c_cau.as_ptr()) };
         let (y_nghia, tra_loi) = if meaning.contains("xịn hơn nữa") {
             ("Thiết kế lại trang đăng nhập web", "Dạ em đi sửa liền")
         } else {
             ("Không hiểu!", "Em không hiểu yêu cầu này!")
         };
         println!("{{\"y_nghia\": \"{}\", \"muc_do\": \"{}%\", \"tra_loi\": \"{}\"}}", y_nghia, diem_c, tra_loi);
     } else {
         println!("Vui lòng nhập câu tiếp theo!");
     }
}
