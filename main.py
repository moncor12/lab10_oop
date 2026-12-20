"""Лабораторная работа № 10. Класс OilWell (вариант А)."""
import math


class OilWell:
    def __init__(self, name: str, q_liq: float, wct: float = 0.0):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Имя скважины должно быть непустым")
        q_val = float(q_liq)
        if not math.isfinite(q_val) or q_val < 0:
            raise ValueError("Дебит должен быть конечным и >= 0")
        self.name = name.strip()
        self.q_liq = q_val
        self.wct = wct

    @property
    def wct(self) -> float:
        return self._wct

    @wct.setter
    def wct(self, value: float) -> None:
        val = float(value)
        if not math.isfinite(val) or not (0.0 <= val <= 1.0):
            raise ValueError("WCT должен быть от 0.0 до 1.0")
        self._wct = val

    def oil_rate(self) -> float:
        return self.q_liq * (1.0 - self.wct)

    def water_rate(self) -> float:
        return self.q_liq * self.wct

    def __repr__(self) -> str:
        return f"OilWell({self.name!r}, {self.q_liq}, {self.wct})"

    def __str__(self) -> str:
        return (f"{self.name} (м³/сут)   "
                f"нефть {self.oil_rate():.2f}    "
                f"вода {self.water_rate():.2f}")


def main() -> None:
    n = 5
    q1 = 100 + 4 * n
    wct1 = (10 + 5 * (n % 15)) / 100
    w1 = OilWell("А-12", q1, wct1)
    w2 = OilWell("Б-7", 90, 0.5)

    print(w1)
    print(w2)
    print(f"Суммарная нефть: {w1.oil_rate() + w2.oil_rate():.2f} м³/сут")

    try:
        w1.wct = 1.5
    except ValueError as e:
        print(f"Ошибка при изменении WCT: {e}")


if __name__ == "__main__":
    main()
