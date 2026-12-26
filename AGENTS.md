# Agent guide

- This repository is a small model-car controller, never a road vehicle control design. Preserve commissioning lock and fail-safe behavior; a successful compile is not physical validation.
- Keep the single selected compact M Pro candidate + DRV8874 + digital RC servo + ESP32-S3 camera architecture. Do not silently substitute unverified drivers or invent dimensions.
- Test real source with the C++ state-machine tests, local simulator HTTP tests, browser tests and ESP32-S3 firmware compile before reporting success. Report untested paths clearly.
- Original mechanical CAD is an envelope study; never depict it as verified LEGO 42204 exact chassis. Record measurement provenance and validate STL scale/manifold. Retain all third-party licenses and do not republish vendor CAD or paid MOC instructions.
- Keep the web app usable without cloud/network Internet. Secure context limitations matter; no exposed WAN control, no hardcoded real credentials. Default commissioning gates remain closed.
- Keep the English-first and Chinese docs consistent, update BOM cost assumptions with dated evidence, and never publish personal photos/identifiers.
