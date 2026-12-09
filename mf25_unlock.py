#!/usr/bin/env python3
"""Offline NCK calculator for the examined WeWins MF25 Azercell B06 firmware."""

import argparse


SUBSTITUTION = (6, 4, 1, 5, 3, 8, 2, 9, 7, 0)


def get_network_unlock_code(imei: str) -> str:
    """Return eight digits. Validate ASCII input, but do not enforce IMEI Luhn."""
    if not isinstance(imei, str) or len(imei) != 15:
        raise ValueError("IMEI должен содержать ровно 15 ASCII-цифр")
    if any(char not in "0123456789" for char in imei):
        raise ValueError("IMEI должен содержать ровно 15 ASCII-цифр")
    values = [SUBSTITUTION[int(char)] for char in imei]
    return "".join(str((sum(values[i:i + 8]) & 0xFF) % 10) for i in range(8))


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Локальный расчёт SIMLOCK/NCK для WeWins MF25 Azercell B06."
    )
    parser.add_argument("imei", nargs="?", help="IMEI: 15 цифр; без аргумента — запрос ввода")
    args = parser.parse_args()
    try:
        imei = args.imei if args.imei is not None else input("IMEI (15 цифр): ").strip()
        code = get_network_unlock_code(imei)
    except (EOFError, KeyboardInterrupt):
        print("\nВвод отменён.")
        return 130
    except ValueError as exc:
        parser.error(str(exc))
    print(code)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
