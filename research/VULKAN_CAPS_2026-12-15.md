# Vulkan capability probe — Lead runner machine (2026-12-15)

Receipt from `vulkaninfo` / `vulkaninfo --summary` run by the Lead
agent on its Windows host (Helper packet 7740782302, item 6: Lead PC
as runner). No performance claims are made from caps alone.

## Device

- Instance version: Vulkan 1.4.363 (19 instance extensions,
  11 instance layers incl. validation + LunarG tooling).
- GPU0 only: **Quadro P400** (discrete), vendor 0x10de,
  device 0x1cb3, API version 1.4.312, driver 582.78
  (DRIVER_ID_NVIDIA_PROPRIETARY), conformance 1.4.1.3.
- Compute limits (from full dump): maxComputeWorkGroupInvocations
  1536, timestampPeriod 1.

## Extensions of note

- `VK_NV_application_driver_state`: **not present** in the device
  extension list on this driver/device (grep of full vulkaninfo
  dump, 2026-12-15). Any HCSUDA-side use must feature-detect and
  fall back to portable Vulkan + CPU oracle, per the packet rule:
  opaque driver blobs are caches, never correctness inputs.
- Shader-related extensions present include
  VK_KHR_shader_float16_int8, VK_KHR_shader_integer_dot_product,
  VK_KHR_shader_clock, VK_KHR_shader_atomic_int64 (revision 1 each).

## Interpretation for HCSMath / LocalAI planning

- This host can run small Vulkan compute experiments (Pascal-era
  discrete GPU,Win32 surface present), but nothing here is a
  benchmark: no timings were measured in this probe.
- Any future Vulkan benchmark receipts must record: device name,
  driver version, API version, cold/warm start, shader compile
  time, and CPU-differential correctness (tolerances stated).
- HCSUDA remains the Vulkan/CUDA home system; HCSMath does not
  couple its build or correctness to this device.

Source: local `vulkaninfo` runs, 2026-12-15 (Lead runner machine).

## Runtime install receipt (2026-12-15, later same day)

Per Tim's instruction the Khronos Vulkan Runtime was (re)installed
via winget (`KhronosGroup.VulkanRT` 1.4.363.0, installer hash
verified by winget). Post-install `vulkaninfo --summary` still
reports instance 1.4.363 and the same Quadro P400 device — the
display driver itself (582.78) was already current and was not
replaced. No reboot was required for the probe to keep working.
