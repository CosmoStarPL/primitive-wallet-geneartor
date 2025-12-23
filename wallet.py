import random
import hashlib

hex_to_bit: dict[str, str] = {
    "0": "0000",
    "1": "0001",
    "2": "0010",
    "3": "0011",
    "4": "0100",
    "5": "0101",
    "6": "0110",
    "7": "0111",
    "8": "1000",
    "9": "1001",
    "a": "1010",
    "b": "1011",
    "c": "1100",
    "d": "1101",
    "e": "1110",
    "f": "1111"
}

wallet_int: int = random.randint(0, 2**128-1)

def fill_recursievly(strP: str, symbol: str, lenP: int) -> str:
    half_res: int = lenP-len(strP)
    return (symbol*half_res)+strP


def decimal_to_binary_128(num: int) -> str:
    def decimal_to_binary(num: int) -> str:
        if num < 2:
            return str(num)

        return decimal_to_binary(num // 2) + str(num % 2)
    return fill_recursievly(decimal_to_binary(num), "0", 128)

def hashed(binary: str) -> str:
    return hashlib.sha256(binary.encode()).hexdigest()

binary_wallet: str = decimal_to_binary_128(wallet_int)

full_wallet = binary_wallet+hex_to_bit[hashed(binary_wallet)[0]]
