class ResourceManager:
    def __init__(self, initial_minerals: int = 50, initial_gas: int = 0) -> None:
        if initial_minerals < 0 or initial_gas < 0:
            raise ValueError("초기 자원은 0 이상이어야 합니다.")
        self._minerals = initial_minerals
        self._gas = initial_gas

    @property
    def minerals(self) -> int:
        return self._minerals

    @property
    def gas(self) -> int:
        return self._gas

    def collect(self, minerals: int = 0, gas: int = 0) -> None:
        """SCV/프로브/드론이 자원을 채취하여 추가합니다."""
        if minerals < 0 or gas < 0:
            raise ValueError("채취량은 0 이상이어야 합니다.")
        self._minerals += minerals
        self._gas += gas

    def spend(self, minerals: int = 0, gas: int = 0) -> None:
        """유닛 생산이나 건물 건설 시 자원을 소비합니다. (잔액 부족 시 에러 발생)"""
        if minerals < 0 or gas < 0:
            raise ValueError("소비량은 0 이상이어야 합니다.")
        if self._minerals < minerals or self._gas < gas:
            raise ValueError(
                f"자원 부족! (현재: 미네랄 {self._minerals}, 가스 {self._gas} / "
                f"필요: 미네랄 {minerals}, 가스 {gas})"
            )
        self._minerals -= minerals
        self._gas -= gas


if __name__ == "__main__":
    print("=" * 40)
    print("  [StarCraft] ResourceManager 시뮬레이션")
    print("=" * 40)

    rm = ResourceManager(initial_minerals=50, initial_gas=0)
    print(f"[초기 상태] 미네랄: {rm.minerals}, 가스: {rm.gas}")

    rm.collect(minerals=8)
    print(f"[SCV 미네랄 8 채취] 미네랄: {rm.minerals}, 가스: {rm.gas}")

    rm.collect(gas=4)
    print(f"[SCV 가스 4 채취] 미네랄: {rm.minerals}, 가스: {rm.gas}")

    rm.spend(minerals=50, gas=0)
    print(f"[마린 1기 생산 (-50 미네랄)] 미네랄: {rm.minerals}, 가스: {rm.gas}")

    print("\n[자원 부족 테스트]")
    try:
        # 탱크 생산 시도 (미네랄 150, 가스 100)
        rm.spend(minerals=150, gas=100)
    except ValueError as e:
        print(f"[X] 탱크 생산 실패: {e}")

    print("\n[직접 수정 시도 방지 테스트]")
    try:
        rm.minerals = 9999  # type: ignore
    except AttributeError as e:
        print(f"[X] 속성 직접 변경 방지: {e}")
