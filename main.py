import logging
import sys

class InvalidAmountError(Exception):
    """Lỗi xảy ra khi số tiền giao dịch âm hoặc bằng 0."""
    pass

class InsufficientBalanceError(Exception):
    """Lỗi xảy ra khi số dư trong ví không đủ để thực hiện giao dịch."""
    pass

class TransactionLogger:
    """Class hỗ trợ cấu hình và ghi log giao dịch."""
    @staticmethod
    def setup_logger():
        logger = logging.getLogger("MoMoLogger")
        logger.setLevel(logging.DEBUG)
        
        if not logger.handlers:
            file_handler = logging.FileHandler("momo_transactions.log", encoding='utf-8')
            file_handler.setLevel(logging.DEBUG)
            
            formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
            file_handler.setFormatter(formatter)
            
            logger.addHandler(file_handler)
        return logger

class Wallet:
    """Class mô phỏng Ví MoMo với các nghiệp vụ nạp, chuyển và tra cứu số dư."""
    def __init__(self):
        self.balance = 0
        self.logger = TransactionLogger.setup_logger()

    def deposit(self, amount):
        """Nghiệp vụ nạp tiền vào ví."""
        if amount <= 0:
            self.logger.error(f"InvalidAmountError: Attempted to process {amount} VND.")
            raise InvalidAmountError("Số tiền giao dịch phải lớn hơn 0.")
        
        self.balance += amount
        self.logger.info(f"Deposit successful: +{amount} VND. Current Balance: {self.balance}")
        return self.balance

    def transfer(self, phone, amount):
        """Nghiệp vụ chuyển tiền."""
        if amount <= 0:
            self.logger.error(f"InvalidAmountError: Attempted to process {amount} VND.")
            raise InvalidAmountError("Số tiền giao dịch phải lớn hơn 0.")
        
        if amount > self.balance:
            self.logger.error(f"InsufficientBalanceError: Attempted to transfer {amount} VND with balance {self.balance} VND.")
            raise InsufficientBalanceError("Số dư của bạn không đủ.")
        
        if amount >= 10000000:
            self.logger.warning(f"High value transaction detected: {amount} VND to {phone}")
            
        self.balance -= amount
        self.logger.info(f"Transfer successful: -{amount} VND to {phone}. Current Balance: {self.balance}")
        return self.balance

    def check_balance(self):
        """Nghiệp vụ kiểm tra số dư."""
        self.logger.info(f"Balance checked. Current Balance: {self.balance}")
        return self.balance

def display_menu():
    """Hiển thị Menu chức năng."""
    print("\n========== VÍ MOMO GIẢ LẬP ==========")
    print("1. Nạp tiền vào ví")
    print("2. Chuyển tiền")
    print("3. Xem số dư hiện tại")
    print("4. Thoát chương trình")
    print("=======================================")

def main():
    wallet = Wallet()
    
    while True:
        display_menu()
        choice = input("Chọn chức năng (1-4): ")

        if choice == '1':
            print("\n--- NẠP TIỀN VÀO VÍ ---")
            try:
                amount_input = input("Nhập số tiền cần nạp: ")
                amount = int(amount_input)
                wallet.deposit(amount)
                print(f"\nNạp tiền thành công: +{amount:,} VND")
                print(f"Số dư hiện tại: {wallet.balance:,} VND")
            except ValueError:
                wallet.logger.error("ValueError: Invalid numeric input for deposit.")
                print("\nLỗi: Vui lòng nhập số tiền hợp lệ.")
            except InvalidAmountError as e:
                print(f"\nLỗi: {e}")

        elif choice == '2':
            print("\n--- CHUYỂN TIỀN ---")
            try:
                phone = input("Nhập số điện thoại người nhận: ")
                if len(phone) != 10 or not phone.isdigit():
                    print("\nLỗi: Số điện thoại phải gồm 10 chữ số.")
                    continue
                    
                amount_input = input("Nhập số tiền cần chuyển: ")
                amount = int(amount_input)
                wallet.transfer(phone, amount)
                
                print(f"\nChuyển tiền thành công tới số điện thoại {phone}.")
                print(f"Số tiền đã chuyển: {amount:,} VND")
                print(f"Số dư còn lại: {wallet.balance:,} VND")
            except ValueError:
                wallet.logger.error("ValueError: Invalid numeric input for transfer.")
                print("\nLỗi: Vui lòng nhập số tiền hợp lệ.")
            except InvalidAmountError as e:
                print(f"\nLỗi: {e}")
            except InsufficientBalanceError as e:
                print(f"\nGiao dịch thất bại: {e}")
                print(f"Số dư hiện tại: {wallet.balance:,} VND")

        elif choice == '3':
            print("\n--- SỐ DƯ VÍ MOMO ---")
            balance = wallet.check_balance()
            print(f"Số dư hiện tại: {balance:,} VND")

        elif choice == '4':
            wallet.logger.info("System shutdown")
            print("\nCảm ơn bạn đã sử dụng dịch vụ.")
            sys.exit()
            
        else:
            print("\nLựa chọn không hợp lệ. Vui lòng chọn (1-4).")

if __name__ == "__main__":
    main()