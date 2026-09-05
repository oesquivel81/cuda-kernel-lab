# Depuración CUDA para direcciones, estructuras y memoria

## Objetivo
Este proyecto sirve para estudiar:
- cómo se calculan índices globales y direcciones en CUDA,
- cómo se almacenan estructuras en memoria,
- cómo leer con precisión el debugger y los prints del kernel,
- cómo interpretar punteros de device y host.

## Archivo de ejemplo
- `debug_cuda_addresses.cu`

## Qué enseña
- `blockIdx.x`, `blockDim.x`, `threadIdx.x`
- `cudaMallocManaged`
- `offsetof(struct, campo)`
- `sizeof(struct)`
- `printf` dentro del kernel para ver direcciones de memoria
- `cudaDeviceSynchronize` para sincronizar el flujo

## Compilar en Windows
Necesitas tener instalados:
1. NVIDIA CUDA Toolkit
2. Microsoft C++ Build Tools / MSVC / Visual Studio 2022 Build Tools

En una terminal de PowerShell:

```powershell
cd /d E:\CudaLLM
call "C:\Program Files (x86)\Microsoft Visual Studio\2022\BuildTools\VC\Auxiliary\Build\vcvarsall.bat" amd64
nvcc -o debug_cuda_addresses.exe .\projects\cuda-kernel-lab\debug_cuda_addresses.cu
.\debug_cuda_addresses.exe
```

## Depuración recomendada
- Usa Visual Studio 2022 con C++/CUDA integration si está disponible.
- Si el CUDA debugger no está en tu entorno, usa prints con `printf` en el kernel para observar:
  - `threadIdx.x`
  - `blockIdx.x`
  - `&vertices[idx]`
  - `d_values`
  - `d_vertices`
  - `values[idx]`
  - `vertices[idx].x/y/z`

## Conceptos clave para leer el debug
- `cudaMallocManaged` crea memoria compartida entre host y device.
- `blockIdx.x * blockDim.x + threadIdx.x` calcula el índice global.
- `sizeof(Vertex)` es el tamaño total de la estructura.
- `offsetof(Vertex, y)` indica la distancia en bytes desde el inicio del struct.
- Cuando se mira un `float*` o `Vertex*`, la dirección no es la misma que la del host; debes pensar en memoria del device.
- En CUDA, la variable del kernel no tiene un valor de host directo; se ve en el device durante la ejecución del kernel.

## Siguiente ejercicio sugerido
Modifica el programa para:
- crear un array de `struct` más grande,
- visualizar `&vertices[i]` y `&vertices[i+1]`,
- calcular la diferencia entre punteros,
- registrar el efecto de `sizeof` y `offsetof`.
