#!/bin/bash
set -euo pipefail

VERSION=1.7.2
PKG_NAME=libunwind
SRC_DIR=$(pwd)/source
ARCHIVE=${PKG_NAME}-${VERSION}.tar.gz
TARGET_DIR=${SRC_DIR}/${PKG_NAME}-${VERSION}

if [ -d "$TARGET_DIR" ]; then
    echo "✅ Source already exists: $TARGET_DIR"
    exit 0
fi

echo "⬇️  Fetching ${PKG_NAME}-${VERSION}..."
mkdir -p "$SRC_DIR"
cd "$SRC_DIR"

URL="https://github.com/libunwind/libunwind/releases/download/v${VERSION}/libunwind-${VERSION}.tar.gz"
curl -fL -o "${ARCHIVE}" "${URL}"

echo "📦  Extracting..."
# 추출 전에 최상위 디렉토리 이름을 파악
TOPDIR=$(tar -tf "${ARCHIVE}" | head -1 | cut -d/ -f1 || true)
tar -xzf "${ARCHIVE}"

# TOPDIR가 비어있지 않고, 현재 디렉토리 내 존재하면 필요시만 이름 변경
if [ -n "${TOPDIR:-}" ] && [ -d "${TOPDIR}" ]; then
    if [ "${TOPDIR}" != "${PKG_NAME}-${VERSION}" ]; then
        mv "${TOPDIR}" "${PKG_NAME}-${VERSION}"
    fi
fi

# 최종 디렉토리 존재 확인
if [ ! -d "${TARGET_DIR}" ]; then
    echo "❌ Expected source directory not found: ${TARGET_DIR}"
    echo "📂 Current contents:"; ls -la
    exit 2
fi

echo "✅ Done: ${TARGET_DIR}"

