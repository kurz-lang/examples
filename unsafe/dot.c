#include <stdint.h>
double c_dot(float *a, float *b, int64_t n, int64_t rounds) { double t = 0; for (int64_t r = 0; r < rounds; r++) { float s = 0; for (int64_t i = 0; i < n; i++) s += a[i] * b[i]; t += s; } return t; }
