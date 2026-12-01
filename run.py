import importlib
import sys

for name in ("veerjan", "Veerjan"):
    try:
        mod = importlib.import_module(name)
        if hasattr(mod, "main"):
            mod.main()
        break
    except ModuleNotFoundError:
        continue
    except KeyboardInterrupt:
        sys.exit(0)
