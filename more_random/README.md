# Sixteen more programs that were written to compare speeds

They were written after the compiler, to find what it is still slow at. Two changes came from them: positions that go around, such as `(x + 1) % width`, mostly need no division, and loops that read the letters of a text look it up once.
