# libunwind 1.7.2 (Major v1)

VFX Platform 2025 compatible build package for libunwind.

## Package Information

- **Package Name**: libunwind
- **Version**: 1.7.2
- **Major Version**: 1
- **Repository**: vfxplatform-2025/libunwind-1
- **Description**: The libunwind library (shared)

## Build Instructions

```bash
rez-build -i
```

## Package Structure

```
libunwind/
├── 1.7.2/
│   ├── package.py      # Rez package configuration
│   ├── rezbuild.py     # Build script
│   ├── get_source.sh   # Source download script (if applicable)
│   └── README.md       # This file
```

## Installation

When built with `install` target, installs to: `/core/Linux/APPZ/packages/libunwind/1.7.2`

## Version Strategy

This repository contains **Major Version 1** of libunwind. Different major versions are maintained in separate repositories:

- Major v1: `vfxplatform-2025/libunwind-1`

## VFX Platform 2025

This package is part of the VFX Platform 2025 initiative, ensuring compatibility across the VFX industry standard software stack.
