# Universal Portable Dataset - MNIST

This repository demonstrates how to encapsulate the MNIST dataset
into the Universal Portable Dataset (UPD) format.

## Goals
- Reference implementation of UPD
- Reproducible dataset generation
- Portable and auditable dataset format

## What this repository contains
- UPD schema
- Build and validation scripts
- Documentation

## What this repository does NOT contain
- No dataset binaries
- No generated UPD files

## Quick start
```bash
python3 scripts/build_upd.py --output mnist.upd
