# def payment(number_bank : str, money: int):
#     if money <= 0:
#         print("Số tiền không được phép âm")
#         return
    
#     try: 
#         # raise ConnectionError("Mất kết nối!")
#         raise ValueError("Dữ liệu không thõa mãn")
#         print(f"Tài khoản {number_bank} thanh toán thành công số tiền {money}")
#     except Exception as e:
#         print(f"Lỗi hệ thống {e}")
#         return
#     else:
#         print("Đã thanh toán thành công!")
#     finally:
#         print("Giao dịch hoàn tất")
    
# payment("199199", 100000)
# def sum(a, b):
#     raise ValueError("Dữ liệu sai")
#     return a + b

# def bangcuchuong():
#     for i in range(2, 10):
#         print(f"====BẢNG CỬU CHƯỞNG {i}====")
#         for j in range(1, 11):
#             result = i * j
#             print(f"{i} x {j} = {result}")
#             raise ValueError("Dữ liệu sai")
        
# def main():
#     sum(10, 20)
#     bangcuchuong()

# main()

#  logging
import logging

logging.basicConfig(
    filename = "data.log",
    filemode = "a", # có nghĩa là ghi đè dữ liệu, "a" ghi tiếp nối dữ liệu
    level = logging.DEBUG,
    format = "%(asctime)s - %(levelname)s - %(message)s"
)

def payment(number_bank : str, money: int):
    if money <= 0:
        print("Số tiền không được phép âm")
        logging.warning(f"Số tài khoản {number_bank} thanh toán số tiền âm!")
        return
    
    try: 
        raise ConnectionError("Mất kết nối!")
        # raise ValueError("Dữ liệu không thõa mãn")
        print(f"Tài khoản {number_bank} thanh toán thành công số tiền {money}")
        logging.info(f"Tài khoản {number_bank} thanh toán thành công số tiền {money}")
    except Exception as e:
        print(f"Lỗi hệ thống {e}")
        logging.critical(f"Lỗi hệ thống: {e}")
        return
    else:
        print("Đã thanh toán thành công!")
        logging.info(f"Tài khoản {number_bank} thanh toán thành công {money}")
    finally:
        print("Giao dịch hoàn tất")

payment("199199", 100000)