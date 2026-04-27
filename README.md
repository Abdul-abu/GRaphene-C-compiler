# Graphene C++

> Compile C++. Zero config. Zero Makefiles. Zero pain.

Graphene is a tiny Python wrapper for `g++` that handles flags, linking, and running for you. Perfect for cybersec tools, CTFs, and quick prototypes.

### Features
- **No build system** - Ditch `make`, `cmake`
- **Auto-linking** - Detects `#include <cpr/cpr.h>` and adds `-lcpr -lcurl` automatically
- **One command** - Compile + run with `graphene main.cpp run`
- **Zero dependencies** - Only needs Python3 and `g++`
- **Cross-folder** - Install globally, use anywhere

### License
 - Do whatever you want.

