# -*- coding: utf-8 -*-
import os, sys, shutil, subprocess

def run_cmd(cmd, cwd=None):
    print(f"[RUN] {cmd}")
    subprocess.run(cmd, cwd=cwd, shell=True, check=True)

def clean_build_dir(path):
    if os.path.exists(path):
        print(f"🧹 Cleaning build directory (excluding build.rxt): {path}")
        for item in os.listdir(path):
            p = os.path.join(path, item)
            if os.path.isfile(p) and item.endswith(".rxt"):
                print(f"🔒 Preserving {item}")
                continue
            if os.path.isdir(p): shutil.rmtree(p)
            elif os.path.exists(p): os.remove(p)

def clean_install_dir(path):
    if os.path.exists(path):
        print(f"🧹 Removing install directory: {path}")
        shutil.rmtree(path)

def ensure_source(version, source_path):
    src_dir = os.path.join(source_path, "source", f"libunwind-{version}")
    if not os.path.exists(src_dir):
        print("🔁 Source missing. Running get_source.sh...")
        run_cmd(f"bash {os.path.join(source_path, 'get_source.sh')}", cwd=source_path)
    if not os.path.exists(src_dir):
        raise FileNotFoundError(f"Source directory still missing: {src_dir}")
    print(f"✅ Source present: {src_dir}")
    return src_dir

def copy_package_py(source_path, install_path):
    src_pkg = os.path.join(source_path, "package.py")
    dst_pkg = os.path.join(install_path, "package.py")
    if os.path.exists(src_pkg):
        print(f"📄 Copying package.py → {dst_pkg}")
        shutil.copy(src_pkg, dst_pkg)

def build(source_path, build_path, install_path, targets):
    version = os.environ.get("REZ_BUILD_PROJECT_VERSION", "1.7.2")
    src_dir = ensure_source(version, source_path)

    clean_build_dir(build_path)
    if "install" in targets:
        install_path = f"/core/Linux/APPZ/packages/libunwind/{version}"
        clean_install_dir(install_path)

    os.makedirs(build_path, exist_ok=True)
    # tarball에는 configure가 포함되어 있어 autotools 불필요
    run_cmd(f"{src_dir}/configure --prefix={install_path} --enable-shared --disable-static", cwd=build_path)
    run_cmd("make -j$(nproc)", cwd=build_path)

    if "install" in targets:
        run_cmd("make install", cwd=build_path)
        copy_package_py(source_path, install_path)

    print("✅ libunwind build complete.")

if __name__ == "__main__":
    build(
        source_path=os.environ["REZ_BUILD_SOURCE_PATH"],
        build_path=os.environ["REZ_BUILD_PATH"],
        install_path=os.environ["REZ_BUILD_INSTALL_PATH"],
        targets=sys.argv[1:]
    )

