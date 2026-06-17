from abc import ABC, abstractmethod


class Champion(ABC):
    def __init__(self, champion_id: str, name: str, base_hp: float, base_atk: float) -> None:
        """
        Khởi tạo thuộc tính chung của tướng.
        Nếu base_hp hoặc base_atk <= 0, tự động đặt về giá trị mặc định 100.
        """
        self.champion_id = champion_id
        self.name = name
        self.base_hp = base_hp if base_hp > 0 else 100
        self.base_atk = base_atk if base_atk > 0 else 100

    @abstractmethod
    def calculate_skill_damage(self) -> float:
        """Tính sát thương kỹ năng — mỗi hệ tướng tự định nghĩa công thức riêng."""
        pass

    def get_combat_power(self) -> float:
        """Tính điểm chiến lực tổng hợp: Máu + Sát thương kỹ năng × 1.5."""
        return self.base_hp + (self.calculate_skill_damage() * 1.5)

    def __add__(self, other: object) -> float:
        """
        Nạp chồng toán tử +.
        Cho phép cộng chiến lực của 2 Champion với nhau,
        hoặc cộng Champion với một số (int/float) để dùng trong sum().
        """
        if isinstance(other, Champion):
            return self.get_combat_power() + other.get_combat_power()
        if isinstance(other, (int, float)):
            return self.get_combat_power() + other
        raise TypeError("Không thể cộng Champion với kiểu dữ liệu này")

    def __radd__(self, other: object) -> float:
        """
        Hỗ trợ phép cộng ngược (khi Champion đứng bên phải).
        Cần thiết để sum([champion1, champion2, ...]) hoạt động đúng
        vì sum() bắt đầu từ 0 (int), tức là 0 + champion1 được gọi trước.
        """
        return self.__add__(other)

    def __gt__(self, other: object) -> bool:
        """Nạp chồng toán tử > để so sánh chiến lực giữa 2 Champion."""
        if isinstance(other, Champion):
            return self.get_combat_power() > other.get_combat_power()
        raise TypeError("Chỉ so sánh được giữa các Champion với nhau")

    @abstractmethod
    def get_extra_info(self) -> str:
        """Trả về thông tin chỉ số riêng của từng hệ tướng."""
        pass

    @abstractmethod
    def get_type(self) -> str:
        """Trả về tên hệ tướng (ví dụ: 'Warrior', 'Mage')."""
        pass


class Warrior(Champion):
    """
    Hệ Chiến Binh — tướng cận chiến, sát thương kỹ năng phụ thuộc vào giáp (shield_bonus).
    Công thức: Sát thương kỹ năng = base_atk × 2 + shield_bonus.
    """

    def __init__(self, champion_id: str, name: str, base_hp: float, base_atk: float, shield_bonus: float) -> None:
        """Khởi tạo Warrior với thuộc tính riêng là shield_bonus (chỉ số giáp)."""
        super().__init__(champion_id, name, base_hp, base_atk)
        self.shield_bonus = shield_bonus

    def calculate_skill_damage(self) -> float:
        """Sát thương kỹ năng Warrior = base_atk × 2 + shield_bonus."""
        return self.base_atk * 2 + self.shield_bonus

    def get_extra_info(self) -> str:
        return f"Armor: {self.shield_bonus}"

    def get_type(self) -> str:
        return "Warrior"


class Mage(Champion):
    """
    Hệ Pháp Sư — tướng tầm xa, sát thương kỹ năng được khuếch đại bởi ability_power.
    Công thức: Sát thương kỹ năng = base_atk × ability_power.
    """

    def __init__(self, champion_id: str, name: str, base_hp: float, base_atk: float, ability_power: float) -> None:
        """Khởi tạo Mage với thuộc tính riêng là ability_power (hệ số phép thuật)."""
        super().__init__(champion_id, name, base_hp, base_atk)
        self.ability_power = ability_power

    def calculate_skill_damage(self) -> float:
        """Sát thương kỹ năng Mage = base_atk × ability_power."""
        return self.base_atk * self.ability_power

    def get_extra_info(self) -> str:
        return f"Mana: {self.ability_power}"

    def get_type(self) -> str:
        return "Mage"

def find_champion(pool: list[Champion], champion_id: str) -> Champion | None:
    """Tìm Champion theo mã trong danh sách. Trả về None nếu không tìm thấy."""
    for champ in pool:
        if champ.champion_id == champion_id:
            return champ
    return None


def is_duplicate_id(pool: list[Champion], champion_id: str) -> bool:
    """Kiểm tra mã tướng đã tồn tại trong bể tướng chưa."""
    return find_champion(pool, champion_id) is not None

def get_positive_float(prompt: str) -> float:
    """
    Yêu cầu người dùng nhập số thực dương.
    Nếu nhập <= 0 hoặc không phải số, tự động dùng giá trị mặc định 100.
    """
    while True:
        try:
            value = float(input(prompt).strip())
            if value <= 0:
                print("Giá trị phải > 0, tự động đặt về 100.")
                return 100.0
            return value
        except ValueError:
            print("Vui lòng nhập số hợp lệ.")

def display_champion_pool(pool: list[Champion]) -> None:
    """Hiển thị toàn bộ bể tướng dạng bảng có cột căn chỉnh."""
    print("\n--- DANH SÁCH QUÂN CỜ TRONG BỂ TƯỚNG ---")
    if not pool:
        print("Bể tướng đang trống.")
        return
    print(f"{'Mã':<8}| {'Tên tướng':<22}| {'Hệ':<10}| {'HP':<8}| {'ATK':<8}| {'Chỉ số riêng':<20}| {'Chiến lực'}")
    print("-------------------------------------------------------------------------------------------------------")
    for champ in pool:
        print(
            f"{champ.champion_id:<8}| {champ.name:<22}| {champ.get_type():<10}| "
            f"{champ.base_hp:<8.0f}| {champ.base_atk:<8.0f}| {champ.get_extra_info():<20}| "
            f"{champ.get_combat_power():.0f}"
        )
    print("-------------------------------------------------------------------------------------------------------")


def add_champion(pool: list[Champion]) -> None:
    """Cho phép người dùng nhập thông tin và thêm tướng mới vào bể tướng."""
    print("\n--- TẠO TƯỚNG MỚI ---")
    print("Chọn hệ tướng:")
    print("  1 - Warrior (Chiến binh)")
    print("  2 - Mage (Pháp sư)")

    type_choice = input("Hệ tướng (1/2): ").strip()
    if type_choice not in ("1", "2"):
        print("Hệ tướng không hợp lệ, hủy thao tác.")
        return

    champion_id = input("Nhập mã tướng: ").strip().upper()
    if not champion_id:
        print("Mã tướng không được để trống.")
        return

    if is_duplicate_id(pool, champion_id):
        print(f"Mã tướng [{champion_id}] đã tồn tại trong bể tướng. Hủy thao tác.")
        return

    name = input("Nhập tên tướng: ").strip()
    if not name:
        print("Tên tướng không được để trống.")
        return

    base_hp = get_positive_float("Nhập HP: ")
    base_atk = get_positive_float("Nhập ATK: ")

    if type_choice == "1":
        shield_bonus = get_positive_float("Nhập Armor: ")
        new_champ = Warrior(champion_id, name, base_hp, base_atk, shield_bonus)
        print(f"\nThêm tướng Warrior thành công!")
    else:
        ability_power = get_positive_float("Nhập Ability Power (hệ số, ví dụ 1.5): ")
        new_champ = Mage(champion_id, name, base_hp, base_atk, ability_power)
        print(f"\nThêm tướng Mage thành công!")

    pool.append(new_champ)
    print(f"Mã: {new_champ.champion_id} | Tên: {new_champ.name} | Chiến lực: {new_champ.get_combat_power():.0f}")


def compare_champions(pool: list[Champion]) -> None:
    """So sánh sức mạnh 2 tướng bằng toán tử > (operator overloading)."""
    print("\n--- SO SÁNH SỨC MẠNH 2 QUÂN CỜ ---")
    id1 = input("Nhập mã tướng thứ nhất: ").strip().upper()
    id2 = input("Nhập mã tướng thứ hai: ").strip().upper()

    champ1 = find_champion(pool, id1)
    champ2 = find_champion(pool, id2)

    if champ1 is None:
        print(f"Mã tướng [{id1}] không hợp lệ, bỏ qua!")
        return
    if champ2 is None:
        print(f"Mã tướng [{id2}] không hợp lệ, bỏ qua!")
        return

    print(f"\nThông tin so sánh:")
    print(f"{champ1.champion_id} - {champ1.name:<20} | Hệ: {champ1.get_type():<8} | Chiến lực: {champ1.get_combat_power():.0f}")
    print(f"{champ2.champion_id} - {champ2.name:<20} | Hệ: {champ2.get_type():<8} | Chiến lực: {champ2.get_combat_power():.0f}")

    if champ1 > champ2:
        print(f"Kết quả: {champ1.champion_id} - {champ1.name} mạnh hơn {champ2.champion_id} - {champ2.name}.")
    elif champ2 > champ1:
        print(f"Kết quả: {champ2.champion_id} - {champ2.name} mạnh hơn {champ1.champion_id} - {champ1.name}.")
    else:
        print("Kết quả: Hai tướng có chiến lực bằng nhau!")


def calculate_team_power(pool: list[Champion]) -> None:
    """
    Tính tổng chiến lực đội hình từ danh sách mã tướng nhập vào.
    Sử dụng sum() kết hợp __radd__ để cộng dồn từ 0.
    """
    print("\n--- TÍNH TỔNG CHIẾN LỰC ĐỘI HÌNH RA SÂN ---")
    raw_input = input("Nhập danh sách mã tướng, cách nhau bằng dấu phẩy: ").strip()
    ids = [id_.strip().upper() for id_ in raw_input.split(",") if id_.strip()]

    if not ids:
        print("Danh sách mã tướng trống.")
        return

    team: list[Champion] = []
    for cid in ids:
        champ = find_champion(pool, cid)
        if champ is None:
            print(f"Mã tướng [{cid}] không hợp lệ, bỏ qua!")
        else:
            team.append(champ)

    if not team:
        print("Không có tướng hợp lệ nào trong đội hình.")
        return

    print("\nDanh sách đội hình:")
    for i, champ in enumerate(team, 1):
        print(f"  {i}. {champ.champion_id} - {champ.name:<20} | Chiến lực: {champ.get_combat_power():.0f}")

    total_power = sum(team)
    print(f"Tổng chiến lực đội hình: {total_power:.0f}")


def main() -> None:
    """Điểm khởi chạy chương trình. Khởi tạo bể tướng mặc định và vòng lặp menu."""
    champion_pool: list[Champion] = [
        Warrior("WAR01", "Rikkei Knight",   1200, 300, 150),
        Warrior("WAR02", "Steel Guardian",  1500, 250, 200),
        Mage   ("MAG01", "Rikkei Wizard",    800, 500, 250),
    ]

    while True:
        print("""
=== MENU CHỨC NĂNG ===
1. Hiển thị bể tướng hiện có
2. Thêm quân cờ mới
3. So sánh 2 quân cờ
4. Tính tổng chiến lực Đội hình ra sân
5. Thoát chương trình
        """)

        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            display_champion_pool(champion_pool)
        elif choice == "2":
            add_champion(champion_pool)
        elif choice == "3":
            compare_champions(champion_pool)
        elif choice == "4":
            calculate_team_power(champion_pool)
        elif choice == "5":
            print("Cảm ơn bạn đã sử dụng Rikkei RPG - Auto-Battler Manager!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng chọn lại.")


if __name__ == "__main__":
    main()