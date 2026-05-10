from typing import Final


class SupplyManager:
    # 클래스 상수: 스타크래프트 최대 인구수 한계 (절대 변경 불가)
    MAX_SUPPLY: Final = 200

    def __init__(self, initial_max: int = 10) -> None:
        # 내부 변수는 _(언더바)를 붙여서 외부 직접 수정을 막는다
        self._current_supply = 0
        self._max_supply = min(initial_max, self.MAX_SUPPLY)

    # ──────────────────────────────────────────
    # @property: 외부에서 읽기만 가능한 "안전한 조회창"
    # ──────────────────────────────────────────
    @property
    def current_supply(self) -> int:
        """현재 사용 중인 인구수"""
        return self._current_supply

    @property
    def max_supply(self) -> int:
        """현재 최대 인구수"""
        return self._max_supply

    # ──────────────────────────────────────────
    # 메서드: 상태를 변경하는 유일한 통로
    # ──────────────────────────────────────────
    def increase_max_supply(self, amount: int) -> None:
        """서플라이 디포/파일런/오버로드 -> 최대 인구수 증가"""
        if amount <= 0:
            raise ValueError("증가량은 0보다 커야 합니다.")
        new_max = self._max_supply + amount
        self._max_supply = min(new_max, self.MAX_SUPPLY)

    def use_supply(self, amount: int) -> None:
        """유닛 생산 -> 인구수 소모 (초과 시 ValueError 발생)"""
        if amount <= 0:
            raise ValueError("소모량은 0보다 커야 합니다.")
        if self._current_supply + amount > self._max_supply:
            raise ValueError(
                f"인구수 부족! 서플라이를 더 건설하세요. "
                f"(현재: {self._current_supply}/{self._max_supply})"
            )
        self._current_supply += amount

    def release_supply(self, amount: int) -> None:
        """유닛 사망 -> 인구수 반환 (0 미만 방지)"""
        if amount <= 0:
            raise ValueError("반환량은 0보다 커야 합니다.")
        self._current_supply = max(0, self._current_supply - amount)


# ──────────────────────────────────────────
# 직접 실행 테스트
# ──────────────────────────────────────────
if __name__ == "__main__":
    print("=" * 40)
    print("  [StarCraft] 테란 인구수 관리 시뮬레이션")
    print("=" * 40)

    sm = SupplyManager(initial_max=10)
    print(f"[초기 상태]        {sm.current_supply}/{sm.max_supply}")

    sm.use_supply(1)
    sm.use_supply(1)
    print(f"[마린 2기 생산]    {sm.current_supply}/{sm.max_supply}")

    sm.increase_max_supply(8)
    print(f"[서플라이 디포 건설] {sm.current_supply}/{sm.max_supply}")

    sm.use_supply(3)
    print(f"[마린 3기 추가]    {sm.current_supply}/{sm.max_supply}")

    sm.release_supply(2)
    print(f"[마린 2기 전사]    {sm.current_supply}/{sm.max_supply}")

    # 인구수 초과 시도
    try:
        sm.use_supply(100)
    except ValueError as e:
        print(f"[생산 실패] {e}")

    # 최대 인구수 200 제한 확인
    sm2 = SupplyManager(initial_max=999)
    print(f"\n[최대 인구수 제한 테스트] initial=999 → max={sm2.max_supply}")

    # 직접 수정 시도 (에러 발생 확인)
    print("\n[직접 수정 시도] sm.current_supply = 999")
    try:
        sm.current_supply = 999  # type: ignore
    except AttributeError as e:
        print(f"❌ 에러 발생: {e}")
