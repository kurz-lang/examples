#include <stdint.h>
#include <stdlib.h>
int64_t c_sieve(int64_t n){uint8_t*f=calloc(n+1,1);int64_t c=0;for(int64_t i=2;i<=n;i++)if(!f[i]){c++;for(int64_t j=i*i;j<=n;j+=i)f[j]=1;}free(f);return c;}
int64_t c_blur(int64_t n,int64_t r){int32_t*a=calloc(n,4),*b=calloc(n,4);for(int64_t i=0;i<n;i++)a[i]=(int32_t)(i*7919%1000);for(int64_t k=0;k<r;k++){for(int64_t i=1;i<n-1;i++)b[i]=(int32_t)(((int64_t)a[i-1]+a[i]+a[i+1])/3);int32_t*t=a;a=b;b=t;}int64_t s=0;for(int64_t i=0;i<n;i++)s+=a[i];free(a);free(b);return s;}
typedef struct L{int64_t v;struct L*n;}L;
int64_t c_chain(int64_t n){L*f=0;for(int64_t i=1;i<=n;i++){L*x=calloc(1,sizeof*x);x->v=i;x->n=f;f=x;}int64_t s=0;while(f){s+=f->v;L*a=f->n;free(f);f=a;}return s;}
int64_t c_mixed(int64_t n){uint64_t x=88172645463325252ull;for(int64_t i=0;i<n;i++)x=x*6364136223846793005ull+1442695040888963407ull;return (int64_t)x;}
