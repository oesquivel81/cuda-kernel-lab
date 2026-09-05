
#include <cstdio>
#include <cuda_runtime.h>

__global__ void plusOne(int* vector, int size)
{
    int indiceGlobal = blockIdx.x * blockDim.x + threadIdx.x;

    if (indiceGlobal < size) {
        vector[indiceGlobal] += 1;
    }
}

int main()
{
    const int size = 8;
    int* vector = nullptr;

    cudaMallocManaged(
        reinterpret_cast<void**>(&vector),
        size * sizeof(int)
    );

    for (int i = 0; i < size; i++) {
        vector[i] = i;
    }

    plusOne<<<1, size>>>(vector, size);
    cudaDeviceSynchronize();

    for (int i = 0; i < size; i++) {
        printf("%d\n", vector[i]);
    }

    cudaFree(vector);

    return 0;
}
