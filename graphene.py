#!/usr/bin/env python3
# File:./graphene
# Location: Project root
# Description: Graphene C++ - Zero-config C++ compiler wrapper

import sys, os, subprocess, re

def find_includes(file):
    libs = []
    try:
        with open(file) as f:
            content = f.read()
            if re.search(r'#include\s*<cpr/cpr.h>', content): libs += ["-lcpr", "-lcurl"]
            if re.search(r'#include\s*<pcap.h>', content): libs += ["-lpcap"]
            if re.search(r'#include\s*<pthread.h>', content): libs += ["-lpthread"]
    except: pass
    return list(set(libs))

def main():
    if len(sys.argv) < 2:
        print("Graphene C++ v1.0")
        print("Usage:./graphene file.cpp [file2.cpp] [-o output] [run]")
        print("Example:./graphene main.cpp util.cpp -o app run")
        sys.exit(1)

    files, extra_args, out, run = [], [], "a.out", False
    i = 1
    while i < len(sys.argv):
        arg = sys.argv[i]
        if arg == "run": run = True
        elif arg == "-o": out = sys.argv[i+1]; i += 1
        elif arg.endswith(".cpp"): files.append(arg)
        else: extra_args.append(arg)
        i += 1

    if not files:
        print("[-] Error: No.cpp files provided")
        sys.exit(1)

    auto_libs = []
    for f in files: auto_libs += find_includes(f)

    cmd = ["g++", "-std=c++17", "-O2", "-Wall"] + extra_args + files + ["-o", out] + auto_libs
    print(f"[Graphene] Compiling: {' '.join(cmd)}")

    result = subprocess.run(cmd)
    if result.returncode!= 0:
        print("[Graphene] Compile failed")
        sys.exit(1)

    print(f"[Graphene] Success -> {out}")

    if run:
        print(f"[Graphene] Running {out}\n" + "-"*30)
        os.system(f"./{out}")

if __name__ == "__main__":
    main()
