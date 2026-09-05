#include <cstdio>
#include <cstddef>
#include <cuda_runtime.h>

struct Vertex {
    float x;
    float y;
    float z;
};

__global__ void inspect_memory(Vertex* vertices, int* values, int count) {
    int idx = threadIdx.x + blockIdx.x * blockDim.x;
    if (idx >= count) {
        return;
    }

    printf(
        "thread=%d block=%d idx=%d\n"
        "  vertices_ptr=%p values_ptr=%p\n"
        "  element_ptr=%p\n"
        "  value_before=%d\n"
        "  vertex=(%.2f, %.2f, %.2f)\n",
        threadIdx.x,
        blockIdx.x,
        idx,
        (void*)vertices,
        (void*)values,
        (void*)&vertices[idx],
        values[idx],
        vertices[idx].x,
        vertices[idx].y,
        vertices[idx].z);

    values[idx] += 10;
    vertices[idx].x += 1.0f;
    vertices[idx].y += 2.0f;
    vertices[idx].z += 3.0f;
}

int main() {
    constexpr int count = 4;

    Vertex* d_vertices = nullptr;
    int* d_values = nullptr;

    cudaError_t err = cudaMallocManaged(&d_vertices, count * sizeof(Vertex));
    if (err != cudaSuccess) {
        std::fprintf(stderr, "cudaMallocManaged(d_vertices) fallo: %s\n", cudaGetErrorString(err));
        return 1;
    }

    err = cudaMallocManaged(&d_values, count * sizeof(int));
    if (err != cudaSuccess) {
        std::fprintf(stderr, "cudaMallocManaged(d_values) fallo: %s\n", cudaGetErrorString(err));
        cudaFree(d_vertices);
        return 1;
    }

    for (int i = 0; i < count; ++i) {
        d_vertices[i].x = static_cast<float>(i);
        d_vertices[i].y = static_cast<float>(i * 10);
        d_vertices[i].z = static_cast<float>(i * 100);
        d_values[i] = i;
    }

    std::printf("Host-side memory layout\n");
    std::printf("  sizeof(Vertex)=%zu\n", sizeof(Vertex));
    std::printf("  offset x=%zu y=%zu z=%zu\n", offsetof(Vertex, x), offsetof(Vertex, y), offsetof(Vertex, z));
    std::printf("  d_vertices=%p\n", (void*)d_vertices);
    std::printf("  d_values=%p\n", (void*)d_values);

    inspect_memory<<<1, count>>>(d_vertices, d_values, count);
    err = cudaDeviceSynchronize();
    if (err != cudaSuccess) {
        std::fprintf(stderr, "cudaDeviceSynchronize fallo: %s\n", cudaGetErrorString(err));
        cudaFree(d_vertices);
        cudaFree(d_values);
        return 1;
    }

    std::printf("After kernel\n");
    for (int i = 0; i < count; ++i) {
        std::printf(
            "  idx=%d value=%d vertex=(%.2f, %.2f, %.2f)\n",
            i,
            d_values[i],
            d_vertices[i].x,
            d_vertices[i].y,
            d_vertices[i].z);
    }

    cudaFree(d_vertices);
    cudaFree(d_values);
    return 0;
}
