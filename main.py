# Phần 1: Phân tích Thiết kế Hệ thống (System Design Document)
# 1. Abstract Base Class (Lớp Equipment)

# Vai trò: Equipment đóng vai trò là một "bản thiết kế gốc" (blueprint) định nghĩa bộ khung chuẩn cho mọi loại trang bị trong game. Nó không thể được khởi tạo trực tiếp thành đối tượng.

# Tác dụng của @abstractmethod: Nó ép buộc mọi lớp con (như Weapon, MagicSword, hoặc sau này là Bow, Staff...) phải tự cung cấp thuật toán riêng cho hàm calculate_total_damage(). Nếu một lập trình viên "hậu bối" tạo lớp Bow nhưng quên định nghĩa hàm này, Python sẽ báo lỗi TypeError ngay tại thời điểm khởi tạo đối tượng thay vì đợi đến lúc vào game mới gây crash hệ thống.

# 2. Multiple Inheritance & MRO (Lớp MagicSword)

# Thứ tự phân giải (MRO): Khi MagicSword kế thừa từ Weapon và MagicMixin, thứ tự tìm kiếm phương thức (Method Resolution Order) của nó sẽ là: MagicSword -> Weapon -> Equipment -> MagicMixin -> object.

# Chiến lược viết hàm __init__: Do Weapon và MagicMixin không chia sẻ chung một lớp cha trực tiếp nào ngoại trừ object (gây khó khăn cho việc dùng super() liên hoàn), cách an toàn và rõ ràng nhất để khởi tạo là gọi đích danh hàm __init__ của từng lớp cha và truyền self vào:

# Weapon.__init__(self, name, base_damage, upgrade_level)

# MagicMixin.__init__(self, magic_power)

# 3. Polymorphism (Tính Đa Hình)

# Trong Chức năng 1 (Xem kho đồ), vòng lặp chỉ cần duyệt qua mảng inventory và gọi lệnh item.calculate_total_damage(). Hệ thống không cần dùng cấu trúc if/else để kiểm tra item đó là Kiếm thường hay Kiếm phép. Mỗi đối tượng sẽ tự động áp dụng đúng công thức tính toán sát thương của lớp mà nó thuộc về. Tính chất này được gọi là Duck Typing.

# 4. Operator Overloading (Mã giả hàm __add__)

# Tham số đầu vào: Hàm nhận 2 tham số: self (đối tượng hiện tại/vũ khí 1) và other (đối tượng được cộng/vũ khí 2).

# Trả về: Một đối tượng Weapon hoàn toàn mới.

# Mã giả (Pseudocode):
# Function __add__(self, other):
#     If 'other' không phải là đối tượng thuộc họ 'Equipment':
#         In ra thông báo "Chỉ có thể dung hợp/so sánh giữa các trang bị!"
#         Return NotImplemented

#     Mới_Tên = "Fusion(" + self.name + " + " + other.name + ")"
#     Mới_SátThương = self.base_damage + other.base_damage
#     Mới_Cấp = self.upgrade_level + other.upgrade_level

#     Return đối tượng Weapon(Mới_Tên, Mới_SátThương, Mới_Cấp)

from abc import ABC, abstractmethod

class Equipment(ABC):
    """Lớp trừu tượng đại diện cho trang bị cơ bản."""
    
    @abstractmethod
    def calculate_total_damage(self):
        pass

    def __gt__(self, other):
        if not isinstance(other, Equipment):
            print("Chỉ có thể dung hợp/so sánh giữa các trang bị!")
            return NotImplemented
        return self.calculate_total_damage() > other.calculate_total_damage()


class Weapon(Equipment):
    """Lớp đại diện cho vũ khí vật lý cơ bản."""
    
    def __init__(self, name, base_damage, upgrade_level=0):
        self.name = name
        self.base_damage = base_damage
        self.upgrade_level = upgrade_level

    def calculate_total_damage(self):
        return self.base_damage + (self.upgrade_level * 10)

    def __add__(self, other):
        if not isinstance(other, Equipment):
            print("Chỉ có thể dung hợp/so sánh giữa các trang bị!")
            return NotImplemented
        
        new_name = f"Fusion({self.name} + {other.name})"
        new_base = self.base_damage + getattr(other, 'base_damage', 0)
        new_upg = self.upgrade_level + getattr(other, 'upgrade_level', 0)
        return Weapon(new_name, new_base, new_upg)


class MagicMixin:
    """Lớp hỗ trợ cung cấp đặc tính phép thuật."""
    
    def __init__(self, magic_power):
        self.magic_power = magic_power

    def cast_glow(self):
        print(f"{getattr(self, 'name', 'Vũ khí')} đang phát sáng rực rỡ!")


class MagicSword(Weapon, MagicMixin):
    """Lớp đại diện cho kiếm ma thuật, thừa kế cả vật lý và phép thuật."""
    
    def __init__(self, name, base_damage, upgrade_level, magic_power):
        Weapon.__init__(self, name, base_damage, upgrade_level)
        MagicMixin.__init__(self, magic_power)

    def calculate_total_damage(self):
        return self.base_damage + (self.upgrade_level * 10) + self.magic_power


def get_positive_int(prompt_text):
    """Hệ thống tự động kiểm tra đầu vào đảm bảo luôn lớn hơn 0."""
    while True:
        try:
            value = int(input(prompt_text))
            if value <= 0:
                print("Giá trị phải lớn hơn 0!")
            else:
                return value
        except ValueError:
            print("Vui lòng nhập một số nguyên hợp lệ!")


def main():
    inventory = []

    while True:
        print("\n===== LÒ RÈN VŨ KHÍ RIKKEI STUDIOS ===================")
        print("1. Xem kho vũ khí & Sát thương tổng")
        print("2. Rèn Vũ khí Vật lý (Tạo Weapon)")
        print("3. Rèn Kiếm Ma Thuật (Tạo MagicSword)")
        print("4. Thẩm định vũ khí (So sánh lớn hơn)")
        print("5. Dung hợp vũ khí (Cộng dồn cấp độ)")
        print("6. Thoát game")
        print("======================================================")
        
        choice = input("Chọn chức năng (1-6): ").strip()

        if choice == '1':
            print("\n--- KHO VŨ KHÍ CỦA NGƯỜI CHƠI ---")
            if not inventory:
                print("Kho vũ khí hiện đang trống.")
                print("Vui lòng rèn vũ khí bằng Chức năng 2 hoặc Chức năng 3.")
            else:
                print(f"{'STT':<4} | {'Tên vũ khí':<29} | {'Loại':<12} | {'Cấp':<5} | Sát thương tổng")
                print("-" * 80)
                for idx, item in enumerate(inventory, 1):
                    item_type = item.__class__.__name__
                    dmg = item.calculate_total_damage()
                    print(f"{idx:<4} | {item.name.title():<29} | {item_type:<12} | {item.upgrade_level:<5} | {dmg}")

        elif choice == '2':
            print("\n--- RÈN VŨ KHÍ VẬT LÝ ---")
            name = input("Nhập tên vũ khí: ").strip().title()
            base_dmg = get_positive_int("Nhập sát thương gốc: ")
            upg_level = get_positive_int("Nhập cấp cường hóa: ")

            new_weapon = Weapon(name, base_dmg, upg_level)
            inventory.append(new_weapon)

            print("\n>> Rèn vũ khí vật lý thành công!")
            print(f"Tên vũ khí: {new_weapon.name}")
            print("Loại: Weapon")
            print(f"Cấp cường hóa: {new_weapon.upgrade_level}")
            print(f"Sát thương tổng: {new_weapon.calculate_total_damage()}")

        elif choice == '3':
            print("\n--- RÈN KIẾM MA THUẬT ---")
            name = input("Nhập tên kiếm ma thuật: ").strip().title()
            base_dmg = get_positive_int("Nhập sát thương gốc: ")
            upg_level = get_positive_int("Nhập cấp cường hóa: ")
            mag_power = get_positive_int("Nhập sức mạnh phép thuật: ")

            new_magic_sword = MagicSword(name, base_dmg, upg_level, mag_power)
            inventory.append(new_magic_sword)

            print("\n>> Rèn kiếm ma thuật thành công!")
            print(f"Tên vũ khí: {new_magic_sword.name}")
            print("Loại: MagicSword")
            print(f"Cấp cường hóa: {new_magic_sword.upgrade_level}")
            print(f"Sát thương gốc: {new_magic_sword.base_damage}")
            print(f"Sức mạnh phép thuật: {new_magic_sword.magic_power}")
            print(f"Sát thương tổng: {new_magic_sword.calculate_total_damage()}")

        elif choice == '4':
            print("\n--- THẨM ĐỊNH VŨ KHÍ ---")
            if len(inventory) < 2:
                print("Cần ít nhất 2 vũ khí trong kho để thẩm định!")
                continue

            w1, w2 = inventory[0], inventory[1]
            
            print("Vũ khí thứ nhất:")
            print(f"{w1.name} | Loại: {w1.__class__.__name__} | Sát thương: {w1.calculate_total_damage()}\n")
            print("Vũ khí thứ hai:")
            print(f"{w2.name} | Loại: {w2.__class__.__name__} | Sát thương: {w2.calculate_total_damage()}\n")

            if w1 > w2:
                print(f"Kết quả: {w1.name} mạnh hơn {w2.name}.")
            elif w2 > w1:
                print(f"Kết quả: {w2.name} mạnh hơn {w1.name}.")
            else:
                print("Kết quả: Hai vũ khí có sức mạnh ngang nhau.")

        elif choice == '5':
            print("\n--- DUNG HỢP VŨ KHÍ ---")
            if len(inventory) < 2:
                print("Cần ít nhất 2 vũ khí trong kho để dung hợp!")
                continue

            w1, w2 = inventory[0], inventory[1]
            print("Đang dung hợp 2 vũ khí đầu tiên trong kho...\n")
            print(f"Vũ khí 1: {w1.name} | Cấp: {w1.upgrade_level} | Sát thương: {w1.calculate_total_damage()}")
            print(f"Vũ khí 2: {w2.name} | Cấp: {w2.upgrade_level} | Sát thương: {getattr(w2, 'base_damage', w2.calculate_total_damage())} ( base_damage)\n")

            fused_weapon = w1 + w2

            if fused_weapon is not NotImplemented:
                del inventory[0:2]
                inventory.append(fused_weapon)

                print(">> Dung hợp vũ khí thành công!")
                print(f"Đã xóa khỏi kho: {w1.name}")
                print(f"Đã xóa khỏi kho: {w2.name}\n")

                print(f"Vũ khí mới: {fused_weapon.name}")
                print("Loại: Weapon")
                print(f"Cấp cường hóa: {fused_weapon.upgrade_level}")
                print(f"Sát thương tổng: {fused_weapon.calculate_total_damage()}")

        elif choice == '6':
            print("\nThoát Lò Rèn. Hẹn gặp lại Anh hùng!")
            break

        else:
            print("\nLựa chọn không hợp lệ, vui lòng chọn từ 1 đến 6.")


if __name__ == "__main__":
    main()