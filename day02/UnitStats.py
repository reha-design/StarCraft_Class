class UnitStats:
    def __init__(self, name: str, max_hp: int, armor: int = 0) -> None:
        if not name:
            raise ValueError("이름은 비어있을 수 없습니다.")
        if max_hp <= 0:
            raise ValueError("최대 체력은 0보다 커야 합니다.")
        if armor < 0:
            raise ValueError("방어력은 0 이상이어야 합니다.")
        
        self._name = name
        self._max_hp = max_hp
        self._hp = max_hp
        self._armor = armor

    @property
    def name(self) -> str:
        return self._name

    @property
    def max_hp(self) -> int:
        return self._max_hp

    @property
    def hp(self) -> int:
        return self._hp

    @property
    def armor(self) -> int:
        return self._armor

    def take_damage(self, amount: int) -> None:
        """유닛이 데미지를 입습니다. (방어력 차감, 0 미만 방지)"""
        if amount < 0:
            raise ValueError("데미지는 0 이상이어야 합니다.")
        # 방어력을 뺀 실제 데미지 적용 (최소 0 이상)
        actual_damage = max(0, amount - self._armor)
        self._hp = max(0, self._hp - actual_damage)

    def heal(self, amount: int) -> None:
        """메딕 등에 의해 유닛의 체력이 회복됩니다. (최대 체력 초과 방지)"""
        if amount < 0:
            raise ValueError("회복량은 0 이상이어야 합니다.")
        self._hp = min(self._max_hp, self._hp + amount)


if __name__ == "__main__":
    print("=" * 40)
    print("  [StarCraft] UnitStats 시뮬레이션")
    print("=" * 40)

    marine = UnitStats(name="Marine", max_hp=40, armor=0)
    print(f"[{marine.name} 생성] HP: {marine.hp}/{marine.max_hp}, 방어력: {marine.armor}")

    marine.take_damage(10)
    print(f"[10 데미지 입음] HP: {marine.hp}/{marine.max_hp}")

    marine.heal(5)
    print(f"[5 회복] HP: {marine.hp}/{marine.max_hp}")

    marine.heal(100)
    print(f"[100 회복 시도 (최대 체력 초과 방지)] HP: {marine.hp}/{marine.max_hp}")

    marine.take_damage(50)
    print(f"[50 데미지 입음 (체력 0 미만 방지)] HP: {marine.hp}/{marine.max_hp}")

    # 유효성 검증 테스트
    print("\n[유효성 검증 테스트]")
    try:
        invalid_unit = UnitStats(name="ErrorUnit", max_hp=-10)
    except ValueError as e:
        print(f"[X] 생성 오류 방지: {e}")
