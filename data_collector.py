# add at top
import os

# in __init__ (after headers)
self.fast_boot = os.getenv("FAST_BOOT", "0") == "1"

# at start of collect_data()
if self.fast_boot:
    logger.info("FAST_BOOT=1 - returning sample data without network calls")
    return self._generate_sample_structure()

# reduce timeouts
# self.session.get(self.dashboard_url, timeout=30) -> timeout=5
# self.session.get(self.base_url, timeout=30) -> timeout=5
# in public reports loop: limit to first link and use timeout=5
