/* WebGPU probe (Q-V20-7, UIUX V21 Wave 7): optional feature-detected
   compute demo. A tiny 4x4 integer matrix multiplication runs on the GPU
   only when `navigator.gpu` is present and an adapter/device can be
   obtained; the CPU reference is always computed too and shown when
   WebGPU is unavailable or fails. No SharedArrayBuffer/COEP dependency.
   Computational demo only - NOT a proof, NOT kernel-checked, and no
   performance claim is made. */
(function () {
  "use strict";
  const SIZE = 4;
  const A = [
    1, 2, 3, 4,
    0, 1, 0, 1,
    2, 0, 1, 0,
    1, 1, 1, 1,
  ];
  const B = [
    1, 0, 2, 1,
    0, 1, 1, 0,
    3, 1, 0, 2,
    1, 2, 0, 1,
  ];

  function cpuMatmul(a, b, n) {
    const out = new Array(n * n).fill(0);
    for (let r = 0; r < n; r++) {
      for (let c = 0; c < n; c++) {
        let sum = 0;
        for (let k = 0; k < n; k++) sum += a[r * n + k] * b[k * n + c];
        out[r * n + c] = sum;
      }
    }
    return out;
  }

  const WGSL = [
    "@group(0) @binding(0) var<storage, read> a: array<u32>;",
    "@group(0) @binding(1) var<storage, read> b: array<u32>;",
    "@group(0) @binding(2) var<storage, read_write> out: array<u32>;",
    "@compute @workgroup_size(16)",
    "fn main(@builtin(global_invocation_id) gid: vec3<u32>) {",
    "  let i = gid.x;",
    "  if (i >= 16u) { return; }",
    "  let row = i / 4u;",
    "  let col = i % 4u;",
    "  var sum = 0u;",
    "  for (var k = 0u; k < 4u; k = k + 1u) {",
    "    sum = sum + a[row * 4u + k] * b[k * 4u + col];",
    "  }",
    "  out[i] = sum;",
    "}",
  ].join("\n");

  function webgpuAvailable() {
    return typeof navigator !== "undefined" && !!navigator.gpu &&
      typeof navigator.gpu.requestAdapter === "function";
  }

  function note(result) {
    result.note = "computational demo only; not a proof; no performance claim";
    return result;
  }

  async function runProbe() {
    const cpu = cpuMatmul(A, B, SIZE);
    if (!webgpuAvailable()) {
      return note({ backend: "cpu_fallback", webgpu_available: false,
        size: SIZE, cpu_result: cpu });
    }
    try {
      const adapter = await navigator.gpu.requestAdapter();
      if (!adapter) {
        return note({ backend: "cpu_fallback", webgpu_available: true,
          reason: "no adapter", size: SIZE, cpu_result: cpu });
      }
      const device = await adapter.requestDevice();
      const module = device.createShaderModule({ code: WGSL });
      const pipeline = device.createComputePipeline({
        layout: "auto", compute: { module, entryPoint: "main" },
      });
      const bytes = SIZE * SIZE * 4;
      const aBuf = device.createBuffer({ size: bytes,
        usage: GPUBufferUsage.STORAGE | GPUBufferUsage.COPY_DST });
      const bBuf = device.createBuffer({ size: bytes,
        usage: GPUBufferUsage.STORAGE | GPUBufferUsage.COPY_DST });
      const outBuf = device.createBuffer({ size: bytes,
        usage: GPUBufferUsage.STORAGE | GPUBufferUsage.COPY_SRC });
      const readBuf = device.createBuffer({ size: bytes,
        usage: GPUBufferUsage.COPY_DST | GPUBufferUsage.MAP_READ });
      device.queue.writeBuffer(aBuf, 0, new Uint32Array(A));
      device.queue.writeBuffer(bBuf, 0, new Uint32Array(B));
      const bind = device.createBindGroup({
        layout: pipeline.getBindGroupLayout(0),
        entries: [
          { binding: 0, resource: { buffer: aBuf } },
          { binding: 1, resource: { buffer: bBuf } },
          { binding: 2, resource: { buffer: outBuf } },
        ],
      });
      const encoder = device.createCommandEncoder();
      const pass = encoder.beginComputePass();
      pass.setPipeline(pipeline);
      pass.setBindGroup(0, bind);
      pass.dispatchWorkgroups(1);
      pass.end();
      encoder.copyBufferToBuffer(outBuf, 0, readBuf, 0, bytes);
      device.queue.submit([encoder.finish()]);
      await readBuf.mapAsync(GPUMapMode.READ);
      const gpu = Array.from(new Uint32Array(readBuf.getMappedRange()));
      readBuf.unmap();
      const match = gpu.length === cpu.length &&
        gpu.every((v, i) => v === cpu[i]);
      return note({ backend: match ? "webgpu" : "webgpu_mismatch_cpu_fallback",
        webgpu_available: true, size: SIZE,
        gpu_result: gpu, cpu_result: cpu, matches_cpu: match });
    } catch (e) {
      return note({ backend: "cpu_fallback", webgpu_available: true,
        reason: String(e), size: SIZE, cpu_result: cpu });
    }
  }

  function setText(id, text) {
    const el = document.getElementById(id);
    if (el) el.textContent = text;
  }

  function setStatus(text, cls) {
    const el = document.getElementById("webgpu-status");
    if (!el) return;
    el.textContent = text;
    el.className = "badge " + cls;
  }

  function detect() {
    if (webgpuAvailable()) {
      setStatus("WebGPU API detected - probe optional (CPU reference always computed)", "b-info");
    } else {
      setStatus("WebGPU not available - CPU fallback (4x4 matmul demo, not a proof)", "b-warn");
    }
  }

  async function runAndShow() {
    setStatus("Running WebGPU probe...", "b-info");
    const result = await runProbe();
    setText("webgpu-out", JSON.stringify(result, null, 2));
    if (result.backend === "webgpu") {
      setStatus("WebGPU result matches the CPU reference (demo only, not a proof)", "b-ok");
    } else {
      setStatus("CPU fallback shown (demo only, not a proof)", "b-warn");
    }
    return result;
  }

  globalThis.__hcsmathWebGpuProbe = {
    A, B, SIZE, cpuMatmul, runProbe, runAndShow, webgpuAvailable,
  };

  const runBtn = document.getElementById("webgpu-run");
  if (runBtn) runBtn.addEventListener("click", () => { runAndShow(); });
  detect();
})();
