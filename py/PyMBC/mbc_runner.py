import os
import sys
import PyMBC

from .mbc_constants import constants


def runner():

    A0, B0 = constants()
    print(f"A0 {A0}  B0 {B0}")

    return

if __name__ == "__main__":

    runner()


