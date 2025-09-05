# -*- coding: utf-8 -*-

name = "libunwind"
version = "1.7.2"
authors = ["libunwind maintainers"]
description = "The libunwind library (shared)"
build_requires = [ "make"]

build_command = "python {root}/rezbuild.py {install}"

def commands():
    env.LD_LIBRARY_PATH.append("{root}/lib")
    env.PKG_CONFIG_PATH.append("{root}/lib/pkgconfig")
    env.CPATH.append("{root}/include")
    env.CMAKE_PREFIX_PATH.append("{root}")
    env.LIBUNWIND_ROOT = "{root}"

