# More programs that were written to compare speeds

They were written after the compiler, to find what it is still slow at. These changes came from them: positions that go around, such as `(x + 1) % width`, mostly need no division; loops read the letters of a text where they are; short loops such as `for dx in -1..1` are written out; and loops that count down check their lists only once.
